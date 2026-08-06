const TOKEN_KEY = "olimpiada_token";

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
  const high = entry.isHighScore ? `<span class="chip gold">Yuqori ball</span>` : "";
  const winner = entry.isWinner ? `<span class="chip good">G‘olib</span>` : "";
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
        <input data-score-for="${entry.id}" type="number" min="0" max="100" step="0.5"
          value="${entry.score}" title="Ball" />
        <input data-action-for="${entry.id}" placeholder="Tasdiq / izoh" value="${escapeAttr(
          entry.action || "",
        )}" maxlength="600" />
        <button type="button" class="btn ghost small" data-save="${entry.id}">Saqlash</button>
        <button type="button" class="btn danger small" data-del="${entry.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="entry-item" data-id="${entry.id}">
    <div class="entry-head">
      <strong>${escapeHtml(entry.number)} · ${escapeHtml(entry.studentName)}</strong>
      <span>
        <span class="chip">${escapeHtml(entry.subjectLabel)}</span>
        <span class="chip">${escapeHtml(entry.levelLabel)}</span>
        <span class="score-pill">${entry.score} ball</span>
        <span class="chip">${escapeHtml(entry.statusLabel)}</span>
        ${high}
        ${winner}
      </span>
    </div>
    <p><strong>Sinf:</strong> ${escapeHtml(entry.className)}</p>
    <p>${escapeHtml(entry.note)}</p>
    <p class="meta-line">
      <span>Bosqich: ${escapeHtml(entry.levelLabel)} · Ball: ${entry.score}</span>
    </p>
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
      <span class="chip">Jami: ${view.entriesCount}</span>
      <span class="chip">O‘rtacha: ${view.averageScore}</span>
      <span class="chip gold">Yuqori (≥${view.highScore || 85}): ${view.highScoreCount}</span>
      <span class="chip good">G‘olib: ${view.winnerCount}</span>
      ${chips(view.statusCounts, view.statusLabels)}
      ${chips(view.levelCounts, view.levelLabels)}
      ${chips(view.subjectCounts, view.subjectLabels)}
    </div>
    ${view.entries.map((e) => renderEntry(e)).join("") || "<p>Hali ishtirokchi yo‘q.</p>"}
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
        <span class="chip">Jami: ${panel.entriesCount}</span>
        <span class="chip">O‘rtacha: ${panel.averageScore}</span>
        <span class="chip gold">Yuqori: ${panel.highScoreCount}</span>
        <span class="chip good">G‘olib: ${panel.winnerCount}</span>
        ${chips(panel.statusCounts, state.meta?.statusLabels || {})}
        ${chips(panel.levelCounts, state.meta?.levelLabels || {})}
      </div>
      ${panel.entries.map((e) => renderEntry(e, { staff: true })).join("") || "<p>Ishtirokchi yo‘q.</p>"}
    </div>`,
    )
    .join("");

  root.querySelectorAll("[data-save]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-save");
      const status = root.querySelector(`[data-status-for="${id}"]`)?.value;
      const action = root.querySelector(`[data-action-for="${id}"]`)?.value || "";
      const scoreRaw = root.querySelector(`[data-score-for="${id}"]`)?.value;
      const score = scoreRaw === "" || scoreRaw == null ? null : Number(scoreRaw);
      try {
        await api(`/api/entries/${id}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status, action, score }),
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
      if (!confirm("Ishtirokchini o‘chirishni tasdiqlaysizmi?")) return;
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
  fillSelect($("#public-subject"), state.meta.subjects, state.meta.subjectLabels, "matematika");
  fillSelect($("#staff-subject"), state.meta.subjects, state.meta.subjectLabels, "matematika");
  fillSelect($("#public-level"), state.meta.levels, state.meta.levelLabels, "maktab");
  fillSelect($("#staff-level"), state.meta.levels, state.meta.levelLabels, "maktab");
  fillSelect($("#staff-status"), state.meta.statuses, state.meta.statusLabels, "ariza");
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
      await openGuest(state.meta?.demoPanelCode || "7AOLMP");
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
          studentName: fd.get("studentName"),
          subject: fd.get("subject"),
          className: fd.get("className"),
          level: fd.get("level"),
          score: Number(fd.get("score") || 0),
          contact: fd.get("contact"),
          note: fd.get("note"),
        }),
      });
      e.target.reset();
      fillMetaSelects();
      note.textContent = "Ariza yuborildi.";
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
          studentName: fd.get("studentName"),
          subject: fd.get("subject"),
          className: fd.get("className"),
          level: fd.get("level"),
          score: Number(fd.get("score") || 0),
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
