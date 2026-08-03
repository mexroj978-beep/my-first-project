(() => {
  const TOKEN_KEY = "ombor_token";

  const views = {
    home: document.getElementById("view-home"),
    guest: document.getElementById("view-guest"),
    staff: document.getElementById("view-staff"),
  };

  const guestForm = document.getElementById("guest-form");
  const guestResult = document.getElementById("guest-result");
  const officeCodeInput = document.getElementById("office-code");
  const useDemo = document.getElementById("use-demo");

  const registerForm = document.getElementById("register-form");
  const staffAuth = document.getElementById("staff-auth");
  const staffOffice = document.getElementById("staff-office");
  const staffHello = document.getElementById("staff-hello");
  const staffMsg = document.getElementById("staff-msg");
  const officeForm = document.getElementById("office-form");
  const entryForm = document.getElementById("entry-form");
  const entryOffice = document.getElementById("entry-office");
  const officesList = document.getElementById("offices-list");
  const logoutBtn = document.getElementById("logout");

  let meta = null;
  let meData = null;

  function token() {
    return localStorage.getItem(TOKEN_KEY) || "";
  }

  function setToken(value) {
    if (value) localStorage.setItem(TOKEN_KEY, value);
    else localStorage.removeItem(TOKEN_KEY);
  }

  function showView(name) {
    Object.entries(views).forEach(([key, el]) => {
      if (!el) return;
      const active = key === name;
      el.hidden = !active;
      if (active) el.dataset.active = "true";
      else delete el.dataset.active;
    });
    document.querySelectorAll(".nav-link").forEach((btn) => {
      btn.setAttribute(
        "aria-current",
        btn.dataset.view === name ? "true" : "false",
      );
    });
  }

  async function api(path, options = {}) {
    const headers = { ...(options.headers || {}) };
    if (options.body && !headers["Content-Type"]) {
      headers["Content-Type"] = "application/json";
    }
    const t = token();
    if (t) headers.Authorization = `Bearer ${t}`;
    const res = await fetch(path, { ...options, headers });
    let data = null;
    try {
      data = await res.json();
    } catch {
      data = null;
    }
    if (!res.ok) {
      const detail = data && (data.detail || data.message);
      throw new Error(
        typeof detail === "string" ? detail : `Xato: ${res.status}`,
      );
    }
    return data;
  }

  function showMsg(text, isError = false) {
    staffMsg.hidden = false;
    staffMsg.textContent = text;
    staffMsg.classList.toggle("error", isError);
  }

  function escapeHtml(value) {
    return String(value ?? "")
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
  }

  function statusBadge(status, label) {
    return `<span class="badge ${escapeHtml(status)}">${escapeHtml(label)}</span>`;
  }

  function toneClass(entry) {
    if (entry.isCancelled) return "is-cancelled";
    if (entry.isDelivered) return "is-delivered";
    if (entry.isReady) return "is-ready";
    if (entry.isPreparing) return "is-preparing";
    if (entry.isPending) return "is-pending";
    return "";
  }

  function entryRows(entries, editable) {
    if (!entries.length) {
      return `<p class="empty">Hozircha buyurtma yo‘q.</p>`;
    }
    return `<ul class="note-list">${entries
      .map((e) => {
        const actions = editable
          ? `<div class="actions">
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(e.id)}" data-next="kutilmoqda">Kutilmoqda</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(e.id)}" data-next="tayyorlanmoqda">Tayyorlanmoqda</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(e.id)}" data-next="tayyor">Tayyor</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(e.id)}" data-next="berildi">Berildi</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(e.id)}" data-next="bekor">Bekor</button>
              <button type="button" class="btn ghost tiny" data-del="${escapeHtml(e.id)}">O‘chirish</button>
            </div>`
          : "";
        return `<li class="note-item ${toneClass(e)}">
          <div class="note-main">
            <strong>${escapeHtml(e.requestDate)} ${escapeHtml(e.requestTime)} · ${escapeHtml(e.title)}</strong>
            ${statusBadge(e.status, e.statusLabel)}
          </div>
          <div class="note-meta">
            <span>${escapeHtml(e.kindLabel)}</span>
            <span>${escapeHtml(e.applicant)}</span>
            ${e.className ? `<span>Sinf: ${escapeHtml(e.className)}</span>` : ""}
            ${e.detail ? `<span>${escapeHtml(e.detail)}</span>` : ""}
          </div>
          ${actions}
        </li>`;
      })
      .join("")}</ul>`;
  }

  function renderOfficeCard(office, editable) {
    return `<article class="board">
      <div class="board-top">
        <div>
          <h3>${escapeHtml(office.name || office.office?.name || "")}</h3>
          <p class="meta">${escapeHtml(office.school || office.office?.school || "")}${
            office.term || office.office?.term
              ? ` · ${escapeHtml(office.term || office.office.term)}`
              : ""
          }${
            office.staffName || office.office?.staffName
              ? ` · ${escapeHtml(office.staffName || office.office.staffName)}`
              : ""
          }</p>
        </div>
        <span class="code-chip">${escapeHtml(office.code || office.office?.code || "")}</span>
      </div>
      <div class="stats">
        <span class="stat">Jami: ${office.entriesCount ?? 0}</span>
        <span class="stat">Kutilmoqda: ${office.pendingCount ?? 0}</span>
        <span class="stat">Tayyorlanmoqda: ${office.preparingCount ?? 0}</span>
        <span class="stat">Tayyor: ${office.readyCount ?? 0}</span>
        <span class="stat">Berildi: ${office.deliveredCount ?? 0}</span>
        <span class="stat">Bekor: ${office.cancelledCount ?? 0}</span>
      </div>
      ${entryRows(office.entries || [], editable)}
    </article>`;
  }

  async function loadMeta() {
    meta = await api("/api/meta");
  }

  async function loadGuest(code) {
    const data = await api(`/api/public/office/${encodeURIComponent(code)}`);
    guestResult.hidden = false;
    guestResult.innerHTML = renderOfficeCard(
      {
        ...data.office,
        entries: data.entries,
        entriesCount: data.entriesCount,
        pendingCount: data.pendingCount,
        preparingCount: data.preparingCount,
        readyCount: data.readyCount,
        deliveredCount: data.deliveredCount,
        cancelledCount: data.cancelledCount,
      },
      false,
    );
  }

  function fillOfficeSelect(offices) {
    entryOffice.innerHTML = offices
      .map(
        (o) =>
          `<option value="${escapeHtml(o.id)}">${escapeHtml(o.name)} (${escapeHtml(o.code)})</option>`,
      )
      .join("");
  }

  async function loadMe() {
    if (!token()) {
      staffAuth.hidden = false;
      staffOffice.hidden = true;
      return;
    }
    try {
      meData = await api("/api/me");
      staffAuth.hidden = true;
      staffOffice.hidden = false;
      staffHello.textContent = `Salom, ${meData.staff.name}`;
      fillOfficeSelect(meData.offices);
      officesList.innerHTML = meData.offices.length
        ? meData.offices.map((o) => renderOfficeCard(o, true)).join("")
        : `<p class="empty">Avval idora yarating.</p>`;
    } catch {
      setToken("");
      staffAuth.hidden = false;
      staffOffice.hidden = true;
    }
  }

  document.querySelectorAll("[data-view]").forEach((el) => {
    el.addEventListener("click", () => {
      const name = el.dataset.view;
      showView(name);
      if (name === "staff") loadMe();
    });
  });

  document.getElementById("brand-home")?.addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  useDemo?.addEventListener("click", () => {
    officeCodeInput.value = meta?.demoOfficeCode || "7AOMBR";
    guestForm.requestSubmit();
  });

  guestForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = officeCodeInput.value.trim();
    try {
      await loadGuest(code);
    } catch (err) {
      guestResult.hidden = false;
      guestResult.innerHTML = `<p class="msg error">${escapeHtml(err.message)}</p>`;
    }
  });

  registerForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(registerForm);
    try {
      const data = await api("/api/staff/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      setToken(data.token);
      showMsg("Ro‘yxatdan o‘tdingiz.");
      await loadMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  officeForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(officeForm);
    try {
      const data = await api("/api/offices", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          term: fd.get("term") || "",
        }),
      });
      showMsg(`Idora yaratildi. Kod: ${data.office.code}`);
      officeForm.reset();
      await loadMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  entryForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(entryForm);
    try {
      await api("/api/entries", {
        method: "POST",
        body: JSON.stringify({
          officeId: fd.get("officeId"),
          title: fd.get("title"),
          kind: fd.get("kind"),
          applicant: fd.get("applicant"),
          requestDate: fd.get("requestDate"),
          requestTime: fd.get("requestTime"),
          className: fd.get("className") || "",
          status: fd.get("status"),
          detail: fd.get("detail") || "",
        }),
      });
      showMsg("Buyurtma qo‘shildi.");
      entryForm.reset();
      if (meData?.offices?.[0]) {
        entryOffice.value = meData.offices[0].id;
      }
      await loadMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  officesList?.addEventListener("click", async (e) => {
    const btn = e.target.closest("button");
    if (!btn) return;
    try {
      if (btn.dataset.status) {
        await api(`/api/entries/${btn.dataset.status}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: btn.dataset.next }),
        });
        showMsg("Holat yangilandi.");
        await loadMe();
      } else if (btn.dataset.del) {
        if (!confirm("Buyurtmani o‘chirasizmi?")) return;
        await api(`/api/entries/${btn.dataset.del}`, { method: "DELETE" });
        showMsg("Buyurtma o‘chirildi.");
        await loadMe();
      }
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  logoutBtn?.addEventListener("click", () => {
    setToken("");
    meData = null;
    staffMsg.hidden = true;
    loadMe();
  });

  loadMeta()
    .then(() => {
      showView("home");
    })
    .catch(() => {
      showView("home");
    });
})();
