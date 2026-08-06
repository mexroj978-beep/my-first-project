const TOKEN_KEY = "tematik_token";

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
  const approved = entry.isApproved ? `<span class="chip good">Tasdiqlangan</span>` : "";
  const reviewing = entry.isReviewing ? `<span class="chip accent">Ko‘rib chiqilmoqda</span>` : "";
  const active = entry.isActive ? `<span class="chip good">Amalda</span>` : "";
  const contact = staff && entry.contact
    ? `<p><strong>Aloqa:</strong> ${escapeHtml(entry.contact)}</p>`
    : "";
  const action = entry.hasAction
    ? `<div class="action"><strong>Izoh:</strong> ${escapeHtml(entry.action)}</div>`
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
        <input data-hours-for="${entry.id}" type="number" min="0" max="500" step="1"
          value="${entry.hours}" title="Soat" />
        <input data-action-for="${entry.id}" placeholder="Izoh / qaror" value="${escapeAttr(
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
        <span class="chip">${escapeHtml(entry.planTypeLabel)}</span>
        <span class="score-pill">${entry.hours} soat</span>
        <span class="chip">${escapeHtml(entry.statusLabel)}</span>
        ${approved}
        ${reviewing}
        ${active}
      </span>
    </div>
    <p><strong>Davr:</strong> ${escapeHtml(entry.period)} ·
      <strong>Fan:</strong> ${escapeHtml(entry.subject)} ·
      <strong>Sinf:</strong> ${escapeHtml(entry.className)}</p>
    <p><strong>Muallif:</strong> ${escapeHtml(entry.teacher)} ·
      <strong>Koordinator:</strong> ${escapeHtml(entry.coordinator)}</p>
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
      <span class="chip">Jami: ${view.plansCount}</span>
      <span class="chip">Loyiha: ${view.draftCount}</span>
      <span class="chip good">Tasdiqlangan: ${view.approvedCount}</span>
      <span class="chip accent">Ko‘rib chiqilmoqda: ${view.reviewingCount}</span>
      <span class="chip">Amalda: ${view.activeCount}</span>
      <span class="chip">Soat: ${view.hoursTotal}</span>
      ${chips(view.statusCounts, view.statusLabels)}
      ${chips(view.typeCounts, view.planTypeLabels)}
    </div>
    ${view.entries.map((e) => renderEntry(e)).join("") || "<p>Hali reja yo‘q.</p>"}
  </div>`;
  $("#public-entry-form").hidden = false;
}

function renderStaff(view) {
  const root = $("#staff-panels");
  if (!view?.panels?.length) {
    root.innerHTML = "<p class=\"hint\">Hali panel yo‘q — yuqoridan yarating.</p>";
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
        <span class="chip">Jami: ${panel.plansCount}</span>
        <span class="chip">Loyiha: ${panel.draftCount}</span>
        <span class="chip good">Tasdiqlangan: ${panel.approvedCount}</span>
        <span class="chip accent">Ko‘rib chiqilmoqda: ${panel.reviewingCount}</span>
        <span class="chip">Amalda: ${panel.activeCount}</span>
        <span class="chip">Soat: ${panel.hoursTotal}</span>
        ${chips(panel.statusCounts, state.meta?.statusLabels || {})}
        ${chips(panel.typeCounts, state.meta?.planTypeLabels || {})}
      </div>
      ${panel.entries.map((e) => renderEntry(e, { staff: true })).join("") || "<p>Reja yo‘q.</p>"}
    </div>`,
    )
    .join("");

  root.querySelectorAll("[data-save]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-save");
      const status = root.querySelector(`[data-status-for="${id}"]`)?.value;
      const action = root.querySelector(`[data-action-for="${id}"]`)?.value || "";
      const hoursRaw = root.querySelector(`[data-hours-for="${id}"]`)?.value;
      const hours = hoursRaw === "" || hoursRaw == null ? null : Number(hoursRaw);
      try {
        await api(`/api/entries/${id}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status, action, hours }),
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
      if (!confirm("Rejani o‘chirishni tasdiqlaysizmi?")) return;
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
    state.meta.planTypes,
    state.meta.planTypeLabels,
    "chorak",
  );
  fillSelect(
    $("#staff-type"),
    state.meta.planTypes,
    state.meta.planTypeLabels,
    "chorak",
  );
  fillSelect($("#staff-status"), state.meta.statuses, state.meta.statusLabels, "loyiha");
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
      await openGuest(state.meta?.demoPanelCode || "7ATEMT");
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
          planType: fd.get("planType"),
          period: fd.get("period"),
          teacher: fd.get("teacher"),
          coordinator: fd.get("coordinator"),
          subject: fd.get("subject"),
          className: fd.get("className"),
          hours: Number(fd.get("hours") || 0),
          contact: fd.get("contact"),
          note: fd.get("note"),
        }),
      });
      e.target.reset();
      fillMetaSelects();
      note.textContent = "Loyiha yuborildi.";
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
          planType: fd.get("planType"),
          period: fd.get("period"),
          teacher: fd.get("teacher"),
          coordinator: fd.get("coordinator"),
          subject: fd.get("subject"),
          className: fd.get("className"),
          hours: Number(fd.get("hours") || 0),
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
