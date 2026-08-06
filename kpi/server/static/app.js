const TOKEN_KEY = "kpi_token";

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

function ragChip(kpi) {
  if (kpi.isGreen) return `<span class="chip good">Yashil</span>`;
  if (kpi.isAmber) return `<span class="chip warn">Sariq</span>`;
  if (kpi.isRed) return `<span class="chip danger">Qizil</span>`;
  return "";
}

function renderKpi(kpi, { staff = false } = {}) {
  const contact = staff && kpi.contact
    ? `<p><strong>Aloqa:</strong> ${escapeHtml(kpi.contact)}</p>`
    : "";
  const action = kpi.hasAction
    ? `<div class="action"><strong>Chora:</strong> ${escapeHtml(kpi.action)}</div>`
    : "";
  const pct = kpi.achievementPct == null ? "—" : `${kpi.achievementPct}%`;
  const actions = staff
    ? `<div class="kpi-actions">
        <select data-status-for="${kpi.id}">
          ${(state.meta?.statuses || [])
            .map(
              (s) =>
                `<option value="${s}" ${s === kpi.status ? "selected" : ""}>${
                  state.meta.statusLabels[s] || s
                }</option>`,
            )
            .join("")}
        </select>
        <input data-actual-for="${kpi.id}" type="number" step="any" min="0" placeholder="Haqiqiy" value="${escapeAttr(
          String(kpi.actual ?? ""),
        )}" />
        <input data-action-for="${kpi.id}" placeholder="Chora matni" value="${escapeAttr(
          kpi.action || "",
        )}" maxlength="600" />
        <button type="button" class="btn ghost small" data-save="${kpi.id}">Saqlash</button>
        <button type="button" class="btn danger small" data-del="${kpi.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="kpi" data-id="${kpi.id}">
    <div class="kpi-head">
      <strong>${escapeHtml(kpi.number)} · ${escapeHtml(kpi.title)}</strong>
      <span>
        <span class="chip">${escapeHtml(kpi.domainLabel)}</span>
        <span class="pct-pill">${escapeHtml(pct)}</span>
        <span class="chip">${escapeHtml(kpi.statusLabel)}</span>
        ${ragChip(kpi)}
      </span>
    </div>
    <p>
      Maqsad: <strong>${escapeHtml(String(kpi.target))}</strong>
      ${escapeHtml(kpi.unit)} · Haqiqiy: <strong>${escapeHtml(String(kpi.actual))}</strong>
      ${escapeHtml(kpi.unit)} · ${escapeHtml(kpi.directionLabel)} · ${escapeHtml(kpi.period)}
    </p>
    <p>${escapeHtml(kpi.note)}</p>
    <p class="meta-line">
      <span>${escapeHtml(kpi.ownerName)}</span>
    </p>
    ${contact}
    ${action}
    ${actions}
  </article>`;
}

function kpiSummary(view) {
  const avg = view.averageAchievement == null ? "—" : `${view.averageAchievement}%`;
  return `<div class="meta-line">
      <span class="chip">Jami: ${view.kpisCount}</span>
      <span class="chip">Ochiq: ${view.openCount}</span>
      <span class="chip">Yangi: ${view.newCount}</span>
      <span class="chip good">O‘rtacha: ${avg}</span>
      <span class="chip good">Yashil: ${view.greenCount}</span>
      <span class="chip warn">Sariq: ${view.amberCount}</span>
      <span class="chip danger">Qizil: ${view.redCount}</span>
      ${chips(view.statusCounts, view.statusLabels || state.meta?.statusLabels || {})}
    </div>`;
}

function renderGuest(view) {
  const box = $("#guest-result");
  const form = $("#public-kpi-form");
  if (!view) {
    box.hidden = true;
    form.hidden = true;
    return;
  }
  const b = view.board;
  box.hidden = false;
  form.hidden = false;
  box.innerHTML = `<div class="board-card">
    <h3>${escapeHtml(b.name)}</h3>
    <div class="meta-line">
      <span>${escapeHtml(b.school)}</span>
      <span>Kod: <strong>${escapeHtml(b.code)}</strong></span>
      <span>${escapeHtml(b.term || "")}</span>
      <span>Mas’ul: ${escapeHtml(b.coordinatorName || "—")}</span>
    </div>
    ${kpiSummary(view)}
    ${
      view.kpis.length
        ? view.kpis.map((k) => renderKpi(k)).join("")
        : `<p class="empty">Hali ochiq KPI yo‘q.</p>`
    }
  </div>`;
}

function renderStaff(view) {
  const box = $("#staff-boards");
  if (!view) {
    box.innerHTML = "";
    return;
  }
  const select = $("#kpi-board");
  select.innerHTML = view.boards
    .map((b) => `<option value="${b.id}">${escapeHtml(b.name)} (${b.code})</option>`)
    .join("");

  if (!view.boards.length) {
    box.innerHTML = `<p class="empty">Avval KPI paneli yarating.</p>`;
    return;
  }

  box.innerHTML = view.boards
    .map((b) => {
      return `<div class="board-card" data-board="${b.id}">
        <h3>${escapeHtml(b.name)}</h3>
        <div class="meta-line">
          <span>${escapeHtml(b.school)}</span>
          <span>Kod: <strong>${escapeHtml(b.code)}</strong></span>
        </div>
        ${kpiSummary({
          ...b,
          statusLabels: state.meta?.statusLabels || {},
        })}
        ${
          b.kpis.length
            ? b.kpis.map((k) => renderKpi(k, { staff: true })).join("")
            : `<p class="empty">KPI yo‘q.</p>`
        }
      </div>`;
    })
    .join("");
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

function applyMeta(meta) {
  state.meta = meta;
  fillSelect($("#public-domain"), meta.domains, meta.domainLabels, "davomat");
  fillSelect($("#public-direction"), meta.directions, meta.directionLabels, "yuqori_yaxshi");
  fillSelect($("#staff-domain"), meta.domains, meta.domainLabels, "davomat");
  fillSelect($("#staff-direction"), meta.directions, meta.directionLabels, "yuqori_yaxshi");
  fillSelect($("#staff-status"), meta.statuses, meta.statusLabels, "yangi");
}

async function loadMeta() {
  const meta = await api("/api/meta");
  applyMeta(meta);
}

async function loadGuest(code) {
  const view = await api(`/api/public/board/${encodeURIComponent(code)}`);
  state.guestCode = view.board.code;
  state.guestView = view;
  $("#board-code").value = view.board.code;
  renderGuest(view);
}

async function loadStaff() {
  if (!state.token) {
    $("#staff-auth").hidden = false;
    $("#staff-board").hidden = true;
    return;
  }
  try {
    const view = await api("/api/me");
    state.staffView = view;
    $("#staff-auth").hidden = true;
    $("#staff-board").hidden = false;
    $("#staff-hello").textContent = `Salom, ${view.coordinator.name}`;
    renderStaff(view);
  } catch {
    state.token = "";
    localStorage.removeItem(TOKEN_KEY);
    $("#staff-auth").hidden = false;
    $("#staff-board").hidden = true;
  }
}

function wireNav() {
  $$("[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const name = btn.dataset.view;
      if (name === "home") showView("home");
      else showView(name);
      if (name === "staff") loadStaff();
    });
  });
  $("#brand-home").addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });
}

function wireGuest() {
  $("#guest-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = new FormData(e.target).get("code");
    try {
      await loadGuest(String(code));
    } catch (err) {
      $("#guest-result").hidden = false;
      $("#guest-result").innerHTML = `<p class="form-note error">${escapeHtml(err.message)}</p>`;
      $("#public-kpi-form").hidden = true;
    }
  });

  $("#use-demo").addEventListener("click", async () => {
    $("#board-code").value = state.meta?.demoBoardCode || "7AKPI";
    await loadGuest($("#board-code").value);
  });

  $("#public-kpi-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const note = $("#public-kpi-note");
    note.hidden = true;
    const fd = new FormData(e.target);
    try {
      await api(`/api/public/board/${encodeURIComponent(state.guestCode)}/kpis`, {
        method: "POST",
        body: JSON.stringify({
          title: fd.get("title"),
          domain: fd.get("domain"),
          direction: fd.get("direction"),
          unit: fd.get("unit"),
          target: Number(fd.get("target")),
          actual: Number(fd.get("actual")),
          period: fd.get("period"),
          ownerName: fd.get("ownerName"),
          contact: fd.get("contact"),
          note: fd.get("note"),
        }),
      });
      e.target.reset();
      fillSelect($("#public-domain"), state.meta.domains, state.meta.domainLabels, "davomat");
      fillSelect(
        $("#public-direction"),
        state.meta.directions,
        state.meta.directionLabels,
        "yuqori_yaxshi",
      );
      note.hidden = false;
      note.className = "form-note";
      note.textContent = "KPI yuborildi.";
      await loadGuest(state.guestCode);
    } catch (err) {
      note.hidden = false;
      note.className = "form-note error";
      note.textContent = err.message;
    }
  });
}

function wireStaff() {
  $("#register-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    const res = await api("/api/coordinators/register", {
      method: "POST",
      body: JSON.stringify({ name: fd.get("name"), phone: fd.get("phone") }),
    });
    state.token = res.token;
    localStorage.setItem(TOKEN_KEY, state.token);
    await loadStaff();
  });

  $("#logout").addEventListener("click", () => {
    state.token = "";
    localStorage.removeItem(TOKEN_KEY);
    state.staffView = null;
    loadStaff();
  });

  $("#board-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    await api("/api/boards", {
      method: "POST",
      body: JSON.stringify({
        name: fd.get("name"),
        school: fd.get("school"),
        term: fd.get("term") || "",
      }),
    });
    e.target.reset();
    await loadStaff();
  });

  $("#kpi-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    await api("/api/kpis", {
      method: "POST",
      body: JSON.stringify({
        boardId: fd.get("boardId"),
        number: fd.get("number") || "",
        title: fd.get("title"),
        domain: fd.get("domain"),
        direction: fd.get("direction"),
        unit: fd.get("unit"),
        target: Number(fd.get("target")),
        actual: Number(fd.get("actual")),
        period: fd.get("period"),
        status: fd.get("status"),
        ownerName: fd.get("ownerName"),
        contact: fd.get("contact"),
        note: fd.get("note"),
      }),
    });
    e.target.reset();
    fillSelect($("#staff-domain"), state.meta.domains, state.meta.domainLabels, "davomat");
    fillSelect(
      $("#staff-direction"),
      state.meta.directions,
      state.meta.directionLabels,
      "yuqori_yaxshi",
    );
    fillSelect($("#staff-status"), state.meta.statuses, state.meta.statusLabels, "yangi");
    await loadStaff();
  });

  $("#staff-boards").addEventListener("click", async (e) => {
    const saveBtn = e.target.closest("[data-save]");
    const delBtn = e.target.closest("[data-del]");
    if (saveBtn) {
      const id = saveBtn.dataset.save;
      const status = $(`[data-status-for="${id}"]`).value;
      const action = $(`[data-action-for="${id}"]`).value;
      const actualRaw = $(`[data-actual-for="${id}"]`).value;
      const payload = { status, action };
      if (actualRaw !== "" && actualRaw != null) {
        payload.actual = Number(actualRaw);
      }
      await api(`/api/kpis/${id}/status`, {
        method: "PATCH",
        body: JSON.stringify(payload),
      });
      await loadStaff();
    }
    if (delBtn) {
      const id = delBtn.dataset.del;
      if (!confirm("KPI ni o‘chirasizmi?")) return;
      await api(`/api/kpis/${id}`, { method: "DELETE" });
      await loadStaff();
    }
  });
}

async function init() {
  wireNav();
  wireGuest();
  wireStaff();
  showView("home");
  await loadMeta();
  if (state.token) await loadStaff();
}

init().catch((err) => {
  console.error(err);
});
