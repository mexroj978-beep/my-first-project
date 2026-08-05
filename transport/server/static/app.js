(() => {
  const TOKEN_KEY = "transport_token";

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
    if (entry.isDone) return "is-done";
    if (entry.isDelayed) return "is-delayed";
    if (entry.isDelivered) return "is-delivered";
    if (entry.isEnRoute) return "is-enroute";
    if (entry.isReady) return "is-ready";
    if (entry.isPlanned) return "is-planned";
    return "";
  }

  function renderEntries(entries, editable) {
    if (!entries.length) {
      return `<p class="empty">Hali safar yo‘q.</p>`;
    }
    const statusOptions = (meta && meta.statuses) || [
      "reja",
      "tayyor",
      "yolda",
      "yetkazildi",
      "kechikish",
      "yakun",
      "bekor",
    ];
    const statusLabels =
      (meta && meta.statusLabels) ||
      (meData && meData.statusLabels) ||
      {};

    return `<ul class="entry-list">${entries
      .map((e) => {
        const actions = editable
          ? `<div class="entry-actions">
              <select class="status-select" data-id="${escapeHtml(e.id)}" aria-label="Holat">
                ${statusOptions
                  .map(
                    (s) =>
                      `<option value="${escapeHtml(s)}" ${
                        s === e.status ? "selected" : ""
                      }>${escapeHtml(statusLabels[s] || s)}</option>`,
                  )
                  .join("")}
              </select>
              <button type="button" class="btn danger" data-delete="${escapeHtml(e.id)}">O‘chirish</button>
            </div>`
          : "";
        return `<li class="entry ${toneClass(e)}">
          <div class="entry-meta">
            <span class="kind-tag">${escapeHtml(e.kindLabel || e.kind)}</span>
            ${statusBadge(e.status, e.statusLabel || e.status)}
          </div>
          <p class="entry-title">${escapeHtml(e.title)}</p>
          <div class="entry-meta">
            <span>${escapeHtml(e.requestDate)} · ${escapeHtml(e.requestTime)}</span>
            <span>${escapeHtml(e.applicant)}</span>
            ${e.className ? `<span>${escapeHtml(e.className)}</span>` : ""}
          </div>
          ${e.detail ? `<p class="meta-line">${escapeHtml(e.detail)}</p>` : ""}
          ${actions}
        </li>`;
      })
      .join("")}</ul>`;
  }

  function renderPublic(data) {
    const o = data.office;
    guestResult.hidden = false;
    guestResult.innerHTML = `
      <article class="board">
        <div class="board-top">
          <div>
            <h3>${escapeHtml(o.name)}</h3>
            <p class="meta-line">${escapeHtml(o.school)}${
              o.term ? ` · ${escapeHtml(o.term)}` : ""
            }</p>
            <p class="meta-line">Dispetcher: ${escapeHtml(o.staffName || "—")}</p>
          </div>
          <span class="code-pill">${escapeHtml(o.code)}</span>
        </div>
        <div class="counts">
          <span class="count">Jami: ${data.entriesCount}</span>
          <span class="count">Reja: ${data.plannedCount}</span>
          <span class="count">Tayyor: ${data.readyCount}</span>
          <span class="count">Yo‘lda: ${data.enRouteCount}</span>
          <span class="count">Yetkazildi: ${data.deliveredCount}</span>
          <span class="count">Kechikish: ${data.delayedCount}</span>
          <span class="count">Yakun: ${data.doneCount}</span>
        </div>
        ${renderEntries(data.entries, false)}
      </article>`;
  }

  function fillOfficeSelect(offices) {
    entryOffice.innerHTML = offices
      .map(
        (o) =>
          `<option value="${escapeHtml(o.id)}">${escapeHtml(o.name)} (${escapeHtml(o.code)})</option>`,
      )
      .join("");
  }

  function renderStaffBoards(offices) {
    if (!offices.length) {
      officesList.innerHTML =
        `<p class="empty">Avval transport parkini yarating.</p>`;
      return;
    }
    officesList.innerHTML = offices
      .map(
        (o) => `
      <article class="board" data-office="${escapeHtml(o.id)}">
        <div class="board-top">
          <div>
            <h3>${escapeHtml(o.name)}</h3>
            <p class="meta-line">${escapeHtml(o.school)}${
              o.term ? ` · ${escapeHtml(o.term)}` : ""
            }</p>
          </div>
          <span class="code-pill">${escapeHtml(o.code)}</span>
        </div>
        <div class="counts">
          <span class="count">Jami: ${o.entriesCount}</span>
          <span class="count">Yo‘lda: ${o.enRouteCount}</span>
          <span class="count">Kechikish: ${o.delayedCount}</span>
          <span class="count">Yakun: ${o.doneCount}</span>
        </div>
        ${renderEntries(o.entries, true)}
      </article>`,
      )
      .join("");

    officesList.querySelectorAll(".status-select").forEach((sel) => {
      sel.addEventListener("change", async () => {
        try {
          await api(`/api/entries/${sel.dataset.id}/status`, {
            method: "PATCH",
            body: JSON.stringify({ status: sel.value }),
          });
          showMsg("Holat yangilandi");
          await loadMe();
        } catch (err) {
          showMsg(err.message, true);
        }
      });
    });

    officesList.querySelectorAll("[data-delete]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (!confirm("Safar yozuvini o‘chirasizmi?")) return;
        try {
          await api(`/api/entries/${btn.dataset.delete}`, { method: "DELETE" });
          showMsg("Safar o‘chirildi");
          await loadMe();
        } catch (err) {
          showMsg(err.message, true);
        }
      });
    });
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
      renderStaffBoards(meData.offices);
      officeForm.hidden = meData.offices.length > 0;
      entryForm.hidden = meData.offices.length === 0;
    } catch {
      setToken("");
      staffAuth.hidden = false;
      staffOffice.hidden = true;
    }
  }

  document.querySelectorAll("[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const name = btn.dataset.view;
      showView(name);
      if (name === "staff") loadMe();
    });
  });

  document.getElementById("brand-home").addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  useDemo.addEventListener("click", () => {
    officeCodeInput.value = (meta && meta.demoOfficeCode) || "7ATRSP";
    guestForm.requestSubmit();
  });

  guestForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = officeCodeInput.value.trim();
    try {
      const data = await api(`/api/public/office/${encodeURIComponent(code)}`);
      renderPublic(data);
    } catch (err) {
      guestResult.hidden = false;
      guestResult.innerHTML = `<p class="msg error">${escapeHtml(err.message)}</p>`;
    }
  });

  registerForm.addEventListener("submit", async (e) => {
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
      showMsg("Kirish muvaffaqiyatli");
      await loadMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  officeForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(officeForm);
    try {
      await api("/api/offices", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          term: fd.get("term") || "",
        }),
      });
      officeForm.reset();
      showMsg("Transport parki yaratildi");
      await loadMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  entryForm.addEventListener("submit", async (e) => {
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
      entryForm.reset();
      if (entryOffice.options.length) entryOffice.selectedIndex = 0;
      showMsg("Safar qo‘shildi");
      await loadMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  logoutBtn.addEventListener("click", () => {
    setToken("");
    meData = null;
    staffMsg.hidden = true;
    loadMe();
  });

  api("/api/meta")
    .then((data) => {
      meta = data;
    })
    .catch(() => {});
})();
