const TOKEN_KEY = "qoratuynuk_token";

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

function escapeHtml(value) {
  return String(value ?? "")
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function renderEntry(entry, { staff = false } = {}) {
  const high = entry.isHigh ? `<span class="chip good">Yuqori aniqliq</span>` : "";
  const low = entry.isLow ? `<span class="chip warn">Past aniqliq</span>` : "";
  const contact =
    staff && entry.contact
      ? `<p><strong>Aloqa:</strong> ${escapeHtml(entry.contact)}</p>`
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
        <input type="number" min="1" max="5" value="${escapeHtml(entry.rating)}" data-rating-for="${entry.id}" aria-label="Aniqliq" />
        <button type="button" class="btn ghost small" data-save-status="${entry.id}">Saqlash</button>
        <button type="button" class="btn ghost small" data-delete="${entry.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="entry">
    <header>
      <h4>${escapeHtml(entry.number)} · ${escapeHtml(entry.title)}</h4>
      <span class="chip">${escapeHtml(entry.statusLabel)}</span>
      <span class="chip muted">${escapeHtml(entry.pillarLabel)}</span>
      <span class="chip muted">${escapeHtml(entry.kindLabel)}</span>
      <span class="chip good">${escapeHtml(entry.ratingLabel)}</span>
      ${high}${low}
    </header>
    <p><strong>${escapeHtml(entry.rhythmLabel)}</strong> · ${escapeHtml(entry.className)} · ${escapeHtml(entry.author)}</p>
    <p>${escapeHtml(entry.date || "Sana yo‘q")} · Kuzatuv: ${escapeHtml(entry.practice)}</p>
    <p>Keyingi qadam: ${escapeHtml(entry.nextStep)}</p>
    <p>${escapeHtml(entry.notes)}</p>
    ${contact}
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
  const p = view.panel;
  box.hidden = false;
  box.innerHTML = `
    <div class="panel-head">
      <h3>${escapeHtml(p.name)}</h3>
      <p>${escapeHtml(p.school)} · ${escapeHtml(p.className || "Sinf")} · ${escapeHtml(p.term || "")}</p>
      <p>Koordinator: ${escapeHtml(p.teacherName || "—")} · Kod: <strong>${escapeHtml(p.code)}</strong></p>
      <div class="metrics">
        <span class="chip">${view.talkCount} yozuv</span>
        <span class="chip muted">Kutilmoqda: ${view.waitingCount}</span>
        <span class="chip muted">Tekshiruvda: ${view.activeCount}</span>
        <span class="chip muted">Tasdiqlandi: ${view.reviewingCount}</span>
        <span class="chip warn">Qayta: ${view.reviseCount}</span>
        <span class="chip good">Bajarildi: ${view.acceptedCount}</span>
        <span class="chip muted">O‘rtacha sifat: ${view.averageRating ?? "—"}</span>
        <span class="chip good">Yuqori: ${view.highCount}</span>
        <span class="chip warn">Past: ${view.lowCount}</span>
      </div>
      <div class="metrics">
        ${chips(view.kindCounts, view.kindLabels)}
        ${chips(view.rhythmCounts, view.rhythmLabels)}
      </div>
    </div>
    <div class="entries">
      ${view.entries.map((e) => renderEntry(e)).join("") || "<p>Hali yozuv yo‘q.</p>"}
    </div>
  `;
  $("#public-entry-form").hidden = false;
}

function renderStaff(view) {
  const box = $("#staff-result");
  if (!view || !view.panels?.length) {
    box.innerHTML = "<p>Hali panel yo‘q. Yuqorida yarating.</p>";
    $("#staff-entry-form").hidden = true;
    return;
  }
  const panel = view.panels[0];
  $("#staff-panel-id").value = panel.id;
  $("#staff-entry-form").hidden = false;
  box.innerHTML = `
    <div class="panel-head">
      <h3>${escapeHtml(panel.name)} · ${escapeHtml(panel.code)}</h3>
      <p>${escapeHtml(panel.school)} · ${escapeHtml(panel.className || "")} · ${escapeHtml(panel.term || "")}</p>
      <div class="metrics">
        <span class="chip">${panel.talkCount} yozuv</span>
        <span class="chip muted">O‘rtacha sifat: ${panel.averageRating ?? "—"}</span>
        <span class="chip good">Yuqori: ${panel.highCount}</span>
        <span class="chip warn">Past: ${panel.lowCount}</span>
      </div>
    </div>
    <div class="entries">
      ${panel.entries.map((e) => renderEntry(e, { staff: true })).join("") || "<p>Hali yozuv yo‘q.</p>"}
    </div>
  `;
}

function fillMetaSelects(meta) {
  fillSelect($("#public-kind"), meta.kinds, meta.kindLabels, "akkresiya");
  fillSelect($("#public-rhythm"), meta.rhythms, meta.rhythmLabels, "kuzatuv");
  fillSelect($("#public-pillar"), meta.pillars, meta.pillarLabels, "kuzatuvchi");
  fillSelect($("#staff-kind"), meta.kinds, meta.kindLabels, "akkresiya");  fillSelect($("#staff-rhythm"), meta.rhythms, meta.rhythmLabels, "kuzatuv");
  fillSelect($("#staff-pillar"), meta.pillars, meta.pillarLabels, "kuzatuvchi");
}

async function loadMeta() {
  state.meta = await api("/api/meta");
  fillMetaSelects(state.meta);
}

async function openGuest(code) {
  const view = await api(`/api/public/panel/${encodeURIComponent(code)}`);
  state.guestCode = code;
  state.guestView = view;
  $("#panel-code").value = code;
  renderGuest(view);
}

async function loadStaff() {
  if (!state.token) {
    $("#register-form").hidden = false;
    $("#staff-workspace").hidden = true;
    return;
  }
  const view = await api("/api/me");
  state.staffView = view;
  $("#register-form").hidden = true;
  $("#staff-workspace").hidden = false;
  $("#staff-hello").textContent = `Salom, ${view.teacher.name}`;
  if (state.meta) {
    fillMetaSelects({ ...state.meta, ...view });
  }
  renderStaff(view);
}

function formPayload(form) {
  const data = new FormData(form);
  const obj = Object.fromEntries(data.entries());
  if (obj.rating !== undefined) obj.rating = Number(obj.rating);
  return obj;
}

function bindEvents() {
  $$("[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const name = btn.dataset.view;
      showView(name);
      if (name === "staff") loadStaff().catch((e) => alert(e.message));
    });
  });

  $("#brand-home")?.addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  $("#use-demo")?.addEventListener("click", () => {
    const code = state.meta?.demoPanelCode || "7AQOR";
    openGuest(code).catch((e) => alert(e.message));
  });

  $("#guest-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = $("#panel-code").value.trim();
    try {
      await openGuest(code);
    } catch (err) {
      alert(err.message);
    }
  });

  $("#public-entry-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const note = $("#public-entry-note");
    note.hidden = true;
    try {
      const payload = formPayload(e.target);
      await api(`/api/public/panel/${encodeURIComponent(state.guestCode)}/entries`, {
        method: "POST",
        body: JSON.stringify(payload),
      });
      e.target.reset();
      fillMetaSelects(state.meta);
      await openGuest(state.guestCode);
      note.textContent = "Yozuv yuborildi.";
      note.hidden = false;
    } catch (err) {
      note.textContent = err.message;
      note.hidden = false;
    }
  });

  $("#register-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      const payload = formPayload(e.target);
      const res = await api("/api/teachers/register", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      state.token = res.token;
      localStorage.setItem(TOKEN_KEY, state.token);
      await loadStaff();
    } catch (err) {
      alert(err.message);
    }
  });

  $("#logout-btn")?.addEventListener("click", () => {
    state.token = "";
    localStorage.removeItem(TOKEN_KEY);
    state.staffView = null;
    loadStaff();
  });

  $("#panel-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      await api("/api/panels", {
        method: "POST",
        body: JSON.stringify(formPayload(e.target)),
      });
      e.target.reset();
      await loadStaff();
    } catch (err) {
      alert(err.message);
    }
  });

  $("#staff-entry-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    try {
      const payload = formPayload(e.target);
      await api("/api/entries", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      e.target.reset();
      $("#staff-panel-id").value = payload.panelId;
      fillMetaSelects(state.meta);
      await loadStaff();
    } catch (err) {
      alert(err.message);
    }
  });

  $("#staff-result")?.addEventListener("click", async (e) => {
    const saveBtn = e.target.closest("[data-save-status]");
    const delBtn = e.target.closest("[data-delete]");
    if (saveBtn) {
      const id = saveBtn.dataset.saveStatus;
      const status = $(`[data-status-for="${id}"]`)?.value;
      const rating = Number($(`[data-rating-for="${id}"]`)?.value);
      try {
        await api(`/api/entries/${id}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status, rating }),
        });
        await loadStaff();
      } catch (err) {
        alert(err.message);
      }
    }
    if (delBtn) {
      const id = delBtn.dataset.delete;
      if (!confirm("O‘chirishni tasdiqlaysizmi?")) return;
      try {
        await api(`/api/entries/${id}`, { method: "DELETE" });
        await loadStaff();
      } catch (err) {
        alert(err.message);
      }
    }
  });
}

async function init() {
  bindEvents();
  showView("home");
  try {
    await loadMeta();
  } catch (err) {
    console.error(err);
  }
  if (state.token) {
    loadStaff().catch(() => {
      state.token = "";
      localStorage.removeItem(TOKEN_KEY);
    });
  }
}

init();
