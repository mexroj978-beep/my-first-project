(() => {
  const TOKEN_KEY = "xulq_token";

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
  const noteForm = document.getElementById("note-form");
  const noteOffice = document.getElementById("note-office");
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

  function noteRows(notes, editable) {
    if (!notes.length) {
      return `<p class="empty">Hozircha xulq qaydi yo‘q.</p>`;
    }
    return `<ul class="note-list">${notes
      .map((n) => {
        const actions = editable
          ? `<div class="actions">
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(n.id)}" data-next="yangi">Yangi</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(n.id)}" data-next="ota_xabardor">Ota xabardor</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(n.id)}" data-next="korib_chiqildi">Ko‘rib chiqildi</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(n.id)}" data-next="yopildi">Yopildi</button>
              <button type="button" class="btn ghost tiny" data-del="${escapeHtml(n.id)}">O‘chirish</button>
            </div>`
          : "";
        const tone = n.isPositive
          ? "is-positive"
          : n.isNegative
            ? "is-negative"
            : "";
        return `<li class="note-item ${n.isNew ? "is-new" : ""} ${tone}">
          <div class="note-main">
            <strong>${escapeHtml(n.studentName)} · ${escapeHtml(n.className)}</strong>
            ${statusBadge(n.status, n.statusLabel)}
          </div>
          <div class="note-meta">
            <span>${escapeHtml(n.noteDate)}${n.noteTime ? ` · ${escapeHtml(n.noteTime)}` : ""}</span>
            <span>${escapeHtml(n.kindLabel)} · ${escapeHtml(n.polarityLabel)}</span>
            ${n.subject ? `<span>${escapeHtml(n.subject)}</span>` : ""}
            ${n.detail ? `<span>${escapeHtml(n.detail)}</span>` : ""}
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
        <span class="stat">Jami: ${office.notesCount ?? 0}</span>
        <span class="stat">Yangi: ${office.newCount ?? 0}</span>
        <span class="stat">Ijobiy: ${office.positiveCount ?? 0}</span>
        <span class="stat">Salbiy: ${office.negativeCount ?? 0}</span>
        <span class="stat">Yopildi: ${office.closedCount ?? 0}</span>
      </div>
      ${noteRows(office.notes || [], editable)}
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
        notes: data.notes,
        notesCount: data.notesCount,
        newCount: data.newCount,
        positiveCount: data.positiveCount,
        negativeCount: data.negativeCount,
        closedCount: data.closedCount,
      },
      false,
    );
  }

  function fillOfficeSelect(offices) {
    noteOffice.innerHTML = offices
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
    officeCodeInput.value = meta?.demoOfficeCode || "7AXULQ";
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

  noteForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(noteForm);
    try {
      await api("/api/notes", {
        method: "POST",
        body: JSON.stringify({
          officeId: fd.get("officeId"),
          studentName: fd.get("studentName"),
          className: fd.get("className"),
          noteDate: fd.get("noteDate"),
          noteTime: fd.get("noteTime") || "",
          kind: fd.get("kind"),
          status: fd.get("status"),
          detail: fd.get("detail") || "",
          subject: fd.get("subject") || "",
        }),
      });
      showMsg("Xulq qaydi qo‘shildi.");
      noteForm.reset();
      if (meData?.offices?.[0]) {
        noteOffice.value = meData.offices[0].id;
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
        await api(`/api/notes/${btn.dataset.status}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: btn.dataset.next }),
        });
        showMsg("Holat yangilandi.");
        await loadMe();
      } else if (btn.dataset.del) {
        if (!confirm("Qaydni o‘chirasizmi?")) return;
        await api(`/api/notes/${btn.dataset.del}`, { method: "DELETE" });
        showMsg("Qayd o‘chirildi.");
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
