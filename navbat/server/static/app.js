(() => {
  const TOKEN_KEY = "navbat_token";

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
  const dutyForm = document.getElementById("duty-form");
  const dutyOffice = document.getElementById("duty-office");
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

  function dutyRows(duties, editable) {
    if (!duties.length) {
      return `<p class="empty">Hozircha navbat yo‘q.</p>`;
    }
    return `<ul class="note-list">${duties
      .map((d) => {
        const actions = editable
          ? `<div class="actions">
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(d.id)}" data-next="rejalashtirilgan">Reja</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(d.id)}" data-next="faol">Faol</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(d.id)}" data-next="bajarildi">Bajarildi</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(d.id)}" data-next="ozgartirildi">O‘zgardi</button>
              <button type="button" class="btn ghost tiny" data-status="${escapeHtml(d.id)}" data-next="bekor">Bekor</button>
              <button type="button" class="btn ghost tiny" data-del="${escapeHtml(d.id)}">O‘chirish</button>
            </div>`
          : "";
        const tone = d.isMorning
          ? "is-morning"
          : d.isDay
            ? "is-day"
            : "is-evening";
        return `<li class="note-item ${d.isOpen ? "is-new" : ""} ${tone}">
          <div class="note-main">
            <strong>${escapeHtml(d.studentName)} · ${escapeHtml(d.className)}</strong>
            ${statusBadge(d.status, d.statusLabel)}
          </div>
          <div class="note-meta">
            <span>${escapeHtml(d.dutyDate)}${d.dutyTime ? ` · ${escapeHtml(d.dutyTime)}` : ""}</span>
            <span>${escapeHtml(d.kindLabel)} · ${escapeHtml(d.shiftLabel)}</span>
            ${d.partner ? `<span>Hamkor: ${escapeHtml(d.partner)}</span>` : ""}
            ${d.detail ? `<span>${escapeHtml(d.detail)}</span>` : ""}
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
        <span class="stat">Jami: ${office.dutiesCount ?? 0}</span>
        <span class="stat">Ochiq: ${office.openCount ?? 0}</span>
        <span class="stat">Faol: ${office.activeCount ?? 0}</span>
        <span class="stat">Bajarildi: ${office.doneCount ?? 0}</span>
        <span class="stat">Bekor: ${office.cancelledCount ?? 0}</span>
      </div>
      ${dutyRows(office.duties || [], editable)}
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
        duties: data.duties,
        dutiesCount: data.dutiesCount,
        openCount: data.openCount,
        activeCount: data.activeCount,
        doneCount: data.doneCount,
        cancelledCount: data.cancelledCount,
      },
      false,
    );
  }

  function fillOfficeSelect(offices) {
    dutyOffice.innerHTML = offices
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
    officeCodeInput.value = meta?.demoOfficeCode || "7ANAVB";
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

  dutyForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(dutyForm);
    try {
      await api("/api/duties", {
        method: "POST",
        body: JSON.stringify({
          officeId: fd.get("officeId"),
          studentName: fd.get("studentName"),
          className: fd.get("className"),
          dutyDate: fd.get("dutyDate"),
          dutyTime: fd.get("dutyTime") || "",
          kind: fd.get("kind"),
          shift: fd.get("shift"),
          status: fd.get("status"),
          detail: fd.get("detail") || "",
          partner: fd.get("partner") || "",
        }),
      });
      showMsg("Navbat qo‘shildi.");
      dutyForm.reset();
      if (meData?.offices?.[0]) {
        dutyOffice.value = meData.offices[0].id;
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
        await api(`/api/duties/${btn.dataset.status}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: btn.dataset.next }),
        });
        showMsg("Holat yangilandi.");
        await loadMe();
      } else if (btn.dataset.del) {
        if (!confirm("Navbatni o‘chirasizmi?")) return;
        await api(`/api/duties/${btn.dataset.del}`, { method: "DELETE" });
        showMsg("Navbat o‘chirildi.");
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
