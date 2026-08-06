const TOKEN_KEY = "medkartochka_token";

const state = {
  token: localStorage.getItem(TOKEN_KEY) || "",
  meta: null,
  guestCode: "",
  guestView: null,
  staffView: null,
};

const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

async function api(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  if (state.token) headers.Authorization = `Bearer ${state.token}`;
  const res = await fetch(path, { ...options, headers });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) {
    const detail = data.detail || "Xatolik";
    throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
  }
  return data;
}

function showView(name) {
  $$(".view").forEach((el) => {
    const active = el.id === `view-${name}`;
    el.hidden = !active;
    if (active) el.dataset.active = "true";
    else delete el.dataset.active;
  });
  $$(".nav-link").forEach((btn) => {
    btn.dataset.active = btn.dataset.view === name ? "true" : "false";
  });
}

function fillSelect(select, values, labels, preferred) {
  if (!select) return;
  select.innerHTML = values
    .map((v) => `<option value="${v}">${labels[v] || labels[String(v)] || v}</option>`)
    .join("");
  if (preferred !== undefined && preferred !== null) {
    const pref = String(preferred);
    const opts = values.map(String);
    if (opts.includes(pref)) select.value = pref;
  }
}

function chips(counts, labels) {
  return Object.entries(counts || {})
    .filter(([, n]) => n > 0)
    .map(([k, n]) => `<span class="chip muted">${labels[k] || k}: ${n}</span>`)
    .join("");
}

function renderEntry(entry, { staff = false } = {}) {
  const high = entry.isHighPriority ? `<span class="chip accent">Yuqori</span>` : "";
  const approved = entry.isApproved ? `<span class="chip good">Tasdiqlangan</span>` : "";
  const contact = staff && entry.contact
    ? `<p><strong>Aloqa:</strong> ${escapeHtml(entry.contact)}</p>`
    : "";
  const action = entry.hasAction
    ? `<div class="action"><strong>Qaror:</strong> ${escapeHtml(entry.action)}</div>`
    : "";
  const actions = staff
    ? `<div class="entry-actions">
        <select data-status-for="${entry.id}">
          ${(state.meta?.statuses || [])
            .map(
              (s) =>
                `<option value="${s}" ${s === entry.status ? "selected" : ""}>${
                  state.meta.statusLabels[s] || s
                }</option>`,
            )
            .join("")}
        </select>
        <select data-priority-for="${entry.id}">
          ${(state.meta?.priorities || [])
            .map(
              (p) =>
                `<option value="${p}" ${p === entry.priority ? "selected" : ""}>${
                  state.meta.priorityLabels[p] || p
                }</option>`,
            )
            .join("")}
        </select>
        <input data-action-for="${entry.id}" placeholder="Qaror / izoh" value="${escapeAttr(
          entry.action || "",
        )}" maxlength="600" />
        <button type="button" class="btn ghost small" data-save="${entry.id}">Saqlash</button>
        <button type="button" class="btn danger small" data-del="${entry.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="entry-item" data-id="${entry.id}">
    <div class="entry-head">
      <strong>${escapeHtml(entry.number)} · ${escapeHtml(entry.title)}</strong>
      <span>
        <span class="chip">${escapeHtml(entry.cardTypeLabel)}</span>
        <span class="score-pill">${escapeHtml(entry.priorityLabel)}</span>
        <span class="chip">${escapeHtml(entry.statusLabel)}</span>
        ${high}
        ${approved}
      </span>
    </div>
    <p><strong>Sana:</strong> ${escapeHtml(entry.cardDate)} ·
      <strong>Sinf:</strong> ${escapeHtml(entry.className)}</p>
    <p><strong>O‘quvchi:</strong> ${escapeHtml(entry.studentName)}</p>
    <p><strong>Tashxis:</strong> ${escapeHtml(entry.diagnosis)}</p>
    <p><strong>Shifokor:</strong> ${escapeHtml(entry.doctorName)}</p>
    <p>${escapeHtml(entry.note)}</p>
    ${contact}
    ${action}
    ${actions}
  </article>`;
}

function renderGuest(view) {
  const box = $("#guest-result");
  if (!view) {
    box.hidden = true;
    box.innerHTML = "";
    return;
  }
  box.hidden = false;
  box.innerHTML = `<div class="board-card">
    <h3>${escapeHtml(view.panel.name)}</h3>
    <p class="meta-line">${escapeHtml(view.panel.school)} · kod ${escapeHtml(view.panel.code)}${
      view.panel.term ? ` · ${escapeHtml(view.panel.term)}` : ""
    }</p>
    <div class="stats">
      <span class="chip">Jami: ${view.cardsCount}</span>
      <span class="chip">Yangi: ${view.newCount}</span>
      <span class="chip accent">Yuqori: ${view.highPriorityCount}</span>
      <span class="chip good">Tasdiqlangan: ${view.approvedCount}</span>
      <span class="chip">Tekshiruv: ${view.reviewCount}</span>
      <span class="chip">Kuzatuv: ${view.watchCount}</span>
      ${chips(view.statusCounts, view.statusLabels)}
      ${chips(view.typeCounts, view.cardTypeLabels)}
    </div>
    ${view.entries.map((e) => renderEntry(e)).join("") || "<p>Hali yozuv yo‘q.</p>"}
  </div>`;
  $("#public-entry-form").hidden = false;
}

function renderStaff(view) {
  const root = $("#staff-panels");
  if (!view?.panels?.length) {
    root.innerHTML = "<p class=\"hint\">Hali daftar yo‘q — yuqoridan yarating.</p>";
    return;
  }
  root.innerHTML = view.panels
    .map(
      (panel) => `<div class="board-card">
      <h3>${escapeHtml(panel.name)}</h3>
      <p class="meta-line">${escapeHtml(panel.school)} · kod <strong>${escapeHtml(
        panel.code,
      )}</strong>${panel.term ? ` · ${escapeHtml(panel.term)}` : ""}</p>
      <div class="stats">
        <span class="chip">Jami: ${panel.cardsCount}</span>
        <span class="chip">Yangi: ${panel.newCount}</span>
        <span class="chip accent">Yuqori: ${panel.highPriorityCount}</span>
        <span class="chip good">Tasdiqlangan: ${panel.approvedCount}</span>
        <span class="chip">Tekshiruv: ${panel.reviewCount}</span>
        <span class="chip">Kuzatuv: ${panel.watchCount}</span>
        ${chips(panel.statusCounts, state.meta?.statusLabels || {})}
        ${chips(panel.typeCounts, state.meta?.cardTypeLabels || {})}
      </div>
      ${panel.entries.map((e) => renderEntry(e, { staff: true })).join("") || "<p>Yozuv yo‘q.</p>"}
    </div>`,
    )
    .join("");

  root.querySelectorAll("[data-save]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-save");
      const status = root.querySelector(`[data-status-for="${id}"]`)?.value;
      const priority = root.querySelector(`[data-priority-for="${id}"]`)?.value;
      const action = root.querySelector(`[data-action-for="${id}"]`)?.value || "";
      try {
        await api(`/api/entries/${id}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status, action, priority }),
        });
        await refreshStaff();
      } catch (err) {
        alert(err.message);
      }
    });
  });

  root.querySelectorAll("[data-del]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-del");
      if (!confirm("Yozuvni o‘chirishni tasdiqlaysizmi?")) return;
      try {
        await api(`/api/entries/${id}`, { method: "DELETE" });
        await refreshStaff();
      } catch (err) {
        alert(err.message);
      }
    });
  });
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
}

function escapeAttr(value) {
  return escapeHtml(value).replaceAll("'", "&#39;");
}

function fillMetaSelects() {
  if (!state.meta) return;
  fillSelect(
    $("#public-type"),
    state.meta.cardTypes,
    state.meta.cardTypeLabels,
    "asosiy",
  );
  fillSelect(
    $("#staff-type"),
    state.meta.cardTypes,
    state.meta.cardTypeLabels,
    "asosiy",
  );
  fillSelect(
    $("#public-priority"),
    state.meta.priorities,
    state.meta.priorityLabels,
    "oddiy",
  );
  fillSelect(
    $("#staff-priority"),
    state.meta.priorities,
    state.meta.priorityLabels,
    "oddiy",
  );
  fillSelect(
    $("#staff-status"),
    state.meta.statuses,
    state.meta.statusLabels,
    "yangi",
  );
}

async function refreshStaff() {
  if (!state.token) return;
  state.staffView = await api("/api/me");
  $("#staff-auth").hidden = true;
  $("#staff-board").hidden = false;
  $("#staff-hello").textContent = `Salom, ${state.staffView.staff.name}`;
  const select = $("#entry-panel");
  select.innerHTML = state.staffView.panels
    .map((p) => `<option value="${p.id}">${escapeHtml(p.name)} (${p.code})</option>`)
    .join("");
  renderStaff(state.staffView);
}

async function openGuest(code) {
  const clean = code.trim().toUpperCase();
  state.guestCode = clean;
  state.guestView = await api(`/api/public/panel/${encodeURIComponent(clean)}`);
  $("#panel-code").value = clean;
  renderGuest(state.guestView);
}

function bind() {
  $$("[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => showView(btn.dataset.view));
  });

  $("#brand-home")?.addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  $("#use-demo")?.addEventListener("click", async () => {
    try {
      await openGuest(state.meta?.demoPanelCode || "7AMEDK");
    } catch (err) {
      alert(err.message);
    }
  });

  $("#guest-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = new FormData(e.target).get("code");
    try {
      await openGuest(String(code || ""));
    } catch (err) {
      alert(err.message);
    }
  });

  $("#public-entry-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const note = $("#public-entry-note");
    note.hidden = true;
    const fd = new FormData(e.target);
    try {
      await api(`/api/public/panel/${encodeURIComponent(state.guestCode)}/entries`, {
        method: "POST",
        body: JSON.stringify({
          title: fd.get("title"),
          cardType: fd.get("cardType"),
          cardDate: fd.get("cardDate"),
          studentName: fd.get("studentName"),
          className: fd.get("className"),
          diagnosis: fd.get("diagnosis"),
          doctorName: fd.get("doctorName"),
          priority: fd.get("priority"),
          contact: fd.get("contact"),
          note: fd.get("note"),
        }),
      });
      e.target.reset();
      fillMetaSelects();
      note.textContent = "Yozuv yuborildi.";
      note.classList.remove("error");
      note.hidden = false;
      await openGuest(state.guestCode);
    } catch (err) {
      note.textContent = err.message;
      note.classList.add("error");
      note.hidden = false;
    }
  });

  $("#register-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    try {
      const res = await api("/api/staff/register", {
        method: "POST",
        body: JSON.stringify({ name: fd.get("name"), phone: fd.get("phone") }),
      });
      state.token = res.token;
      localStorage.setItem(TOKEN_KEY, state.token);
      await refreshStaff();
    } catch (err) {
      alert(err.message);
    }
  });

  $("#logout")?.addEventListener("click", () => {
    state.token = "";
    localStorage.removeItem(TOKEN_KEY);
    state.staffView = null;
    $("#staff-board").hidden = true;
    $("#staff-auth").hidden = false;
    $("#staff-panels").innerHTML = "";
  });

  $("#panel-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    try {
      await api("/api/panels", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          term: fd.get("term") || "",
        }),
      });
      e.target.reset();
      await refreshStaff();
    } catch (err) {
      alert(err.message);
    }
  });

  $("#entry-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    try {
      await api("/api/entries", {
        method: "POST",
        body: JSON.stringify({
          panelId: fd.get("panelId"),
          number: fd.get("number") || "",
          title: fd.get("title"),
          cardType: fd.get("cardType"),
          cardDate: fd.get("cardDate"),
          studentName: fd.get("studentName"),
          className: fd.get("className"),
          diagnosis: fd.get("diagnosis"),
          doctorName: fd.get("doctorName"),
          priority: fd.get("priority"),
          status: fd.get("status"),
          contact: fd.get("contact"),
          note: fd.get("note"),
        }),
      });
      e.target.reset();
      fillMetaSelects();
      await refreshStaff();
    } catch (err) {
      alert(err.message);
    }
  });
}

async function boot() {
  bind();
  try {
    state.meta = await api("/api/meta");
    fillMetaSelects();
  } catch {
    state.meta = null;
  }
  if (state.token) {
    try {
      await refreshStaff();
    } catch {
      state.token = "";
      localStorage.removeItem(TOKEN_KEY);
    }
  }
}

boot();
