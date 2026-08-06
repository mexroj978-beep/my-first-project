const TOKEN_KEY = "fikr_token";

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

function fillNpsSelect(select, preferred = 7) {
  if (!select) return;
  const values = Array.from({ length: 11 }, (_, i) => i);
  const labels = Object.fromEntries(
    values.map((n) => {
      let tag = "Tanqidchi";
      if (n >= 9) tag = "Tarafdor";
      else if (n >= 7) tag = "Neytral";
      return [n, `${n} — ${tag}`];
    }),
  );
  fillSelect(select, values, labels, preferred);
}

function chips(counts, labels) {
  return Object.entries(counts || {})
    .filter(([, n]) => n > 0)
    .map(([k, n]) => `<span class="chip muted">${labels[k] || k}: ${n}</span>`)
    .join("");
}

function renderFeedback(feedback, { staff = false } = {}) {
  const detractor = feedback.isDetractor ? `<span class="chip warn">Tanqidchi</span>` : "";
  const promoter = feedback.isPromoter ? `<span class="chip good">Tarafdor</span>` : "";
  const contact = staff && feedback.contact
    ? `<p><strong>Aloqa:</strong> ${escapeHtml(feedback.contact)}</p>`
    : "";
  const reply = feedback.hasReply
    ? `<div class="reply"><strong>Javob:</strong> ${escapeHtml(feedback.reply)}</div>`
    : "";
  const actions = staff
    ? `<div class="feedback-actions">
        <select data-status-for="${feedback.id}">
          ${(state.meta?.statuses || [])
            .map(
              (s) =>
                `<option value="${s}" ${s === feedback.status ? "selected" : ""}>${
                  state.meta.statusLabels[s] || s
                }</option>`,
            )
            .join("")}
        </select>
        <input data-reply-for="${feedback.id}" placeholder="Javob matni" value="${escapeAttr(
          feedback.reply || "",
        )}" maxlength="600" />
        <button type="button" class="btn ghost small" data-save="${feedback.id}">Saqlash</button>
        <button type="button" class="btn danger small" data-del="${feedback.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="feedback" data-id="${feedback.id}">
    <div class="feedback-head">
      <strong>${escapeHtml(feedback.number)} · ${escapeHtml(feedback.title)}</strong>
      <span>
        <span class="chip">${escapeHtml(feedback.themeLabel)}</span>
        <span class="nps-pill">NPS ${escapeHtml(String(feedback.nps))}</span>
        <span class="chip">${escapeHtml(feedback.statusLabel)}</span>
        ${detractor}
        ${promoter}
      </span>
    </div>
    <p>${escapeHtml(feedback.body)}</p>
    <p class="meta-line">
      <span>${escapeHtml(feedback.authorName)}</span>
    </p>
    ${contact}
    ${reply}
    ${actions}
  </article>`;
}

function npsSummary(view) {
  const idx = view.npsIndex == null ? "—" : view.npsIndex;
  const avg = view.averageNps == null ? "—" : view.averageNps;
  return `<div class="meta-line">
      <span class="chip">Jami: ${view.feedbacksCount}</span>
      <span class="chip">Ochiq: ${view.openCount}</span>
      <span class="chip">Yangi: ${view.newCount}</span>
      <span class="chip good">NPS indeks: ${idx}</span>
      <span class="chip">O‘rtacha: ${avg}</span>
      <span class="chip warn">Tanqidchi: ${view.detractorCount}</span>
      <span class="chip good">Tarafdor: ${view.promoterCount}</span>
      ${chips(view.statusCounts, view.statusLabels || state.meta?.statusLabels || {})}
    </div>`;
}

function renderGuest(view) {
  const box = $("#guest-result");
  const form = $("#public-feedback-form");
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
    ${npsSummary(view)}
    ${
      view.feedbacks.length
        ? view.feedbacks.map((f) => renderFeedback(f)).join("")
        : `<p class="empty">Hali ochiq fikr yo‘q.</p>`
    }
  </div>`;
}

function renderStaff(view) {
  const box = $("#staff-boards");
  if (!view) {
    box.innerHTML = "";
    return;
  }
  const select = $("#feedback-board");
  select.innerHTML = view.boards
    .map((b) => `<option value="${b.id}">${escapeHtml(b.name)} (${b.code})</option>`)
    .join("");

  if (!view.boards.length) {
    box.innerHTML = `<p class="empty">Avval fikr paneli yarating.</p>`;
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
        ${npsSummary({
          ...b,
          statusLabels: state.meta?.statusLabels || {},
        })}
        ${
          b.feedbacks.length
            ? b.feedbacks.map((f) => renderFeedback(f, { staff: true })).join("")
            : `<p class="empty">Fikr yo‘q.</p>`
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
  fillSelect($("#public-theme"), meta.themes, meta.themeLabels, "dars");
  fillNpsSelect($("#public-nps"), 7);
  fillSelect($("#staff-theme"), meta.themes, meta.themeLabels, "dars");
  fillNpsSelect($("#staff-nps"), 7);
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
      $("#public-feedback-form").hidden = true;
    }
  });

  $("#use-demo").addEventListener("click", async () => {
    $("#board-code").value = state.meta?.demoBoardCode || "7AFIKR";
    await loadGuest($("#board-code").value);
  });

  $("#public-feedback-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const note = $("#public-feedback-note");
    note.hidden = true;
    const fd = new FormData(e.target);
    try {
      await api(`/api/public/board/${encodeURIComponent(state.guestCode)}/feedbacks`, {
        method: "POST",
        body: JSON.stringify({
          title: fd.get("title"),
          theme: fd.get("theme"),
          nps: Number(fd.get("nps")),
          authorName: fd.get("authorName"),
          contact: fd.get("contact"),
          body: fd.get("body"),
        }),
      });
      e.target.reset();
      fillSelect($("#public-theme"), state.meta.themes, state.meta.themeLabels, "dars");
      fillNpsSelect($("#public-nps"), 7);
      note.hidden = false;
      note.className = "form-note";
      note.textContent = "Fikr yuborildi.";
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

  $("#feedback-form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    await api("/api/feedbacks", {
      method: "POST",
      body: JSON.stringify({
        boardId: fd.get("boardId"),
        number: fd.get("number") || "",
        title: fd.get("title"),
        theme: fd.get("theme"),
        nps: Number(fd.get("nps")),
        status: fd.get("status"),
        authorName: fd.get("authorName"),
        contact: fd.get("contact"),
        body: fd.get("body"),
      }),
    });
    e.target.reset();
    fillSelect($("#staff-theme"), state.meta.themes, state.meta.themeLabels, "dars");
    fillNpsSelect($("#staff-nps"), 7);
    fillSelect($("#staff-status"), state.meta.statuses, state.meta.statusLabels, "yangi");
    await loadStaff();
  });

  $("#staff-boards").addEventListener("click", async (e) => {
    const saveBtn = e.target.closest("[data-save]");
    const delBtn = e.target.closest("[data-del]");
    if (saveBtn) {
      const id = saveBtn.dataset.save;
      const status = $(`[data-status-for="${id}"]`).value;
      const reply = $(`[data-reply-for="${id}"]`).value;
      await api(`/api/feedbacks/${id}/status`, {
        method: "PATCH",
        body: JSON.stringify({ status, reply }),
      });
      await loadStaff();
    }
    if (delBtn) {
      const id = delBtn.dataset.del;
      if (!confirm("Fikrni o‘chirasizmi?")) return;
      await api(`/api/feedbacks/${id}`, { method: "DELETE" });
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
