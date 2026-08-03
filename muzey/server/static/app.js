(() => {
  const TOKEN_KEY = "muzey_token";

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
    if (entry.isArchived) return "is-archived";
    if (entry.isExhibiting) return "is-exhibiting";
    if (entry.isFinished) return "is-finished";
    if (entry.isAnnounced) return "is-announced";
    if (entry.isPreparing) return "is-preparing";
    if (entry.isPlanned) return "is-planned";
    return "";
  }

  function entryRow(entry, { manage = false } = {}) {
    const classPart = entry.className
      ? ` · ${escapeHtml(entry.className)}`
      : "";
    const detail = entry.detail
      ? `<p class="entry-meta">${escapeHtml(entry.detail)}</p>`
      : "";
    const actions = manage
      ? `<div class="entry-actions">
          <select data-status-for="${escapeHtml(entry.id)}" aria-label="Holat">
            ${(meta?.statuses || []).map((s) => {
              const label = meta?.statusLabels?.[s] || s;
              const selected = s === entry.status ? "selected" : "";
              return `<option value="${escapeHtml(s)}" ${selected}>${escapeHtml(label)}</option>`;
            }).join("")}
          </select>
          <button type="button" class="btn danger small" data-delete="${escapeHtml(entry.id)}">O‘chirish</button>
        </div>`
      : "";
    return `<li class="entry ${toneClass(entry)}">
      <div class="entry-top">
        <p class="entry-title">${escapeHtml(entry.title)}</p>
        ${statusBadge(entry.status, entry.statusLabel)}
      </div>
      <p class="entry-meta">
        <span class="kind-tag">${escapeHtml(entry.kindLabel)}</span>
        · ${escapeHtml(entry.requestDate)} ${escapeHtml(entry.requestTime)}
        · ${escapeHtml(entry.applicant)}${classPart}
      </p>
      ${detail}
      ${actions}
    </li>`;
  }

  function renderBoard(office, entries, counts, { manage = false } = {}) {
    const list =
      entries.length === 0
        ? `<p class="empty">Hali ekspozitsiya yo‘q.</p>`
        : `<ul class="entry-list">${entries.map((e) => entryRow(e, { manage })).join("")}</ul>`;
    return `<article class="board">
      <h3>${escapeHtml(office.name)}</h3>
      <div class="meta-row">
        <span>${escapeHtml(office.school)}</span>
        ${office.term ? `<span>${escapeHtml(office.term)}</span>` : ""}
        <span class="code-pill">${escapeHtml(office.code)}</span>
        ${office.staffName ? `<span>Mas’ul: ${escapeHtml(office.staffName)}</span>` : ""}
      </div>
      <div class="stats">
        <span class="stat">Jami: ${counts.entriesCount ?? 0}</span>
        <span class="stat">Reja: ${counts.plannedCount ?? 0}</span>
        <span class="stat">Tayyorlash: ${counts.preparingCount ?? 0}</span>
        <span class="stat">E’lon: ${counts.announcedCount ?? 0}</span>
        <span class="stat">Ekspozitsiya: ${counts.exhibitingCount ?? 0}</span>
        <span class="stat">Yakun: ${counts.finishedCount ?? 0}</span>
      </div>
      ${list}
    </article>`;
  }

  function renderGuest(data) {
    guestResult.hidden = false;
    guestResult.innerHTML = renderBoard(data.office, data.entries, data, {
      manage: false,
    });
  }

  function fillOfficeSelect(offices) {
    entryOffice.innerHTML = offices
      .map(
        (o) =>
          `<option value="${escapeHtml(o.id)}">${escapeHtml(o.name)} (${escapeHtml(o.code)})</option>`,
      )
      .join("");
  }

  function renderStaff() {
    if (!meData) return;
    const offices = meData.offices || [];
    staffHello.textContent = `Salom, ${meData.staff.name}`;
    fillOfficeSelect(offices);
    if (offices.length === 0) {
      officesList.innerHTML = `<p class="empty">Avval idora yarating.</p>`;
      return;
    }
    officesList.innerHTML = offices
      .map((o) =>
        renderBoard(o, o.entries || [], o, {
          manage: true,
        }),
      )
      .join("");

    officesList.querySelectorAll("[data-status-for]").forEach((select) => {
      select.addEventListener("change", async () => {
        try {
          await api(`/api/entries/${select.dataset.statusFor}/status`, {
            method: "PATCH",
            body: JSON.stringify({ status: select.value }),
          });
          showMsg("Holat yangilandi");
          await refreshMe();
        } catch (err) {
          showMsg(err.message, true);
        }
      });
    });

    officesList.querySelectorAll("[data-delete]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (!confirm("Ekspozitsiyani o‘chirasizmi?")) return;
        try {
          await api(`/api/entries/${btn.dataset.delete}`, { method: "DELETE" });
          showMsg("Ekspozitsiya o‘chirildi");
          await refreshMe();
        } catch (err) {
          showMsg(err.message, true);
        }
      });
    });
  }

  async function refreshMe() {
    meData = await api("/api/me");
    staffAuth.hidden = true;
    staffOffice.hidden = false;
    renderStaff();
  }

  async function bootStaff() {
    if (!token()) {
      staffAuth.hidden = false;
      staffOffice.hidden = true;
      return;
    }
    try {
      await refreshMe();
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
      if (name === "staff") bootStaff();
    });
  });

  document.getElementById("brand-home")?.addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  useDemo?.addEventListener("click", () => {
    officeCodeInput.value = meta?.demoOfficeCode || "7AMUZY";
    guestForm.requestSubmit();
  });

  guestForm?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = officeCodeInput.value.trim();
    try {
      const data = await api(`/api/public/office/${encodeURIComponent(code)}`);
      renderGuest(data);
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
      showMsg("Ro‘yxatdan o‘tdingiz");
      await refreshMe();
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
      officeForm.reset();
      showMsg(`Idora yaratildi. Kod: ${data.office.code}`);
      await refreshMe();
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
      entryForm.reset();
      if (entryOffice.options.length) entryOffice.selectedIndex = 0;
      showMsg("Ekspozitsiya qo‘shildi");
      await refreshMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  logoutBtn?.addEventListener("click", () => {
    setToken("");
    meData = null;
    staffAuth.hidden = false;
    staffOffice.hidden = true;
    staffMsg.hidden = true;
  });

  async function init() {
    try {
      meta = await api("/api/meta");
      if (officeCodeInput && !officeCodeInput.value) {
        officeCodeInput.placeholder = meta.demoOfficeCode || "7AMUZY";
      }
    } catch {
      meta = {
        statuses: [
          "reja",
          "tayyorlash",
          "elon",
          "ekspozitsiya",
          "yakun",
          "arxiv",
          "bekor",
        ],
        statusLabels: {
          reja: "Rejada",
          tayyorlash: "Tayyorlash",
          elon: "E’lon",
          ekspozitsiya: "Ekspozitsiya",
          yakun: "Yakunlandi",
          arxiv: "Arxiv",
          bekor: "Bekor",
        },
        demoOfficeCode: "7AMUZY",
      };
    }
    showView("home");
  }

  init();
})();
