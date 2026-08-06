const TOKEN_KEY = "inklyuziya_token";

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

function escapeAttr(value) {
  return escapeHtml(value).replace(/'/g, "&#39;");
}

function renderEntry(entry, { staff = false } = {}) {
  const high = entry.isHighPriority ? `<span class="chip warn">Yuqori</span>` : "";
  const score =
    entry.hasScore || entry.score
      ? `<span class="chip good">Taraqqiyot: ${escapeHtml(entry.score)}</span>`
      : "";
  const contact =
    staff && entry.contact
      ? `<p><strong>Aloqa:</strong> ${escapeHtml(entry.contact)}</p>`
      : "";
  const conclusion = entry.hasConclusion
    ? `<div class="conclusion"><strong>Xulosa:</strong> ${escapeHtml(entry.conclusion)}</div>`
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
        <select data-score-for="${entry.id}">
          <option value="">Taraqqiyot —</option>
          ${[1, 2, 3, 4, 5]
            .map(
              (n) =>
                `<option value="${n}" ${String(entry.score) === String(n) ? "selected" : ""}>${n}</option>`,
            )
            .join("")}
        </select>
        <input class="full" data-conclusion-for="${entry.id}" placeholder="Xulosa" value="${escapeAttr(
          entry.conclusion || "",
        )}" maxlength="600" />
        <button type="button" class="btn ghost small" data-save="${entry.id}">Saqlash</button>
        <button type="button" class="btn danger small" data-del="${entry.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="entry" data-id="${entry.id}">
    <h4>${escapeHtml(entry.number)} · ${escapeHtml(entry.title)}</h4>
    <div class="meta">
      <span class="chip">${escapeHtml(entry.kindLabel || entry.kind)}</span>
      <span class="chip muted">${escapeHtml(entry.needLabel || entry.need)}</span>
      <span class="chip muted">${escapeHtml(entry.statusLabel || entry.status)}</span>
      <span class="chip muted">${escapeHtml(entry.priorityLabel || entry.priority)}</span>
      ${high}${score}
    </div>
    <p><strong>${escapeHtml(entry.student)}</strong> · ${escapeHtml(entry.className)} · ${escapeHtml(
      entry.date || "sana yo‘q",
    )}</p>
    <p>Mutaxassis: ${escapeHtml(entry.specialist)}</p>
    <p>${escapeHtml(entry.notes)}</p>
    ${contact}
    ${conclusion}
    ${actions}
  </article>`;
}

function renderPanelSummary(view, { staff = false } = {}) {
  const panel = view.panel || view;
  const entries = view.entries || [];
  const avg =
    view.averageScore != null ? `<span class="chip good">O‘rtacha: ${view.averageScore}</span>` : "";
  return `
    <div class="board-head">
      <h3>${escapeHtml(panel.name)}</h3>
      <p>${escapeHtml(panel.school)} · kod <strong>${escapeHtml(panel.code)}</strong>${
        panel.term ? ` · ${escapeHtml(panel.term)}` : ""
      }${panel.coordinatorName ? ` · ${escapeHtml(panel.coordinatorName)}` : ""}</p>
    </div>
    <div class="metrics">
      <span class="chip">Jami: ${view.recordsCount ?? entries.length}</span>
      <span class="chip muted">Yangi: ${view.newCount || 0}</span>
      <span class="chip muted">Reja: ${view.plannedCount || 0}</span>
      <span class="chip muted">Jarayonda: ${view.inProgressCount || 0}</span>
      <span class="chip muted">Baholangan: ${view.scoredCount || 0}</span>
      <span class="chip warn">Yuqori: ${view.highPriorityCount || 0}</span>
      ${avg}
    </div>
    <div class="metrics">${chips(view.kindCounts, view.kindLabels || state.meta?.kindLabels || {})}</div>
    <div class="metrics">${chips(view.needCounts, view.needLabels || state.meta?.needLabels || {})}</div>
    <div class="list">
      ${entries.map((e) => renderEntry(e, { staff })).join("") || "<p class='sub'>Hozircha yozuv yo‘q.</p>"}
    </div>
  `;
}

async function loadMeta() {
  state.meta = await api("/api/meta");
  fillSelect($("#public-kind"), state.meta.kinds, state.meta.kindLabels, "individual");
  fillSelect($("#public-need"), state.meta.needs, state.meta.needLabels, "boshqa");
  fillSelect($("#public-priority"), state.meta.priorities, state.meta.priorityLabels, "oddiy");
  fillSelect($("#staff-kind"), state.meta.kinds, state.meta.kindLabels, "individual");
  fillSelect($("#staff-need"), state.meta.needs, state.meta.needLabels, "boshqa");
  fillSelect($("#staff-priority"), state.meta.priorities, state.meta.priorityLabels, "oddiy");
}

async function openGuestPanel(code) {
  const view = await api(`/api/public/panel/${encodeURIComponent(code)}`);
  state.guestCode = view.panel.code;
  state.guestView = view;
  const box = $("#guest-result");
  box.hidden = false;
  box.innerHTML = renderPanelSummary(view, { staff: false });
  $("#public-entry-form").hidden = false;
  $("#panel-code").value = view.panel.code;
}

async function refreshStaff() {
  if (!state.token) return;
  const data = await api("/api/me");
  state.staffView = data;
  const box = $("#staff-result");
  if (!data.panels.length) {
    box.innerHTML = "<p class='sub'>Hali panel yo‘q — yuqoridan yarating.</p>";
    $("#entry-form").hidden = true;
    return;
  }
  const panel = data.panels[0];
  $("#entry-form").hidden = false;
  $("#entry-panel-id").value = panel.id;
  box.innerHTML = data.panels
    .map((p) =>
      renderPanelSummary(
        {
          panel: p,
          entries: p.entries,
          recordsCount: p.recordsCount,
          newCount: p.newCount,
          plannedCount: p.plannedCount,
          inProgressCount: p.inProgressCount,
          scoredCount: p.scoredCount,
          highPriorityCount: p.highPriorityCount,
          averageScore: p.averageScore,
          kindCounts: p.kindCounts,
          needCounts: p.needCounts,
          kindLabels: data.kindLabels,
          needLabels: data.needLabels,
        },
        { staff: true },
      ),
    )
    .join("");
  bindStaffActions();
}

function bindStaffActions() {
  $$("[data-save]").forEach((btn) => {
    btn.onclick = async () => {
      const id = btn.dataset.save;
      const status = $(`[data-status-for="${id}"]`)?.value;
      const priority = $(`[data-priority-for="${id}"]`)?.value;
      const scoreRaw = $(`[data-score-for="${id}"]`)?.value;
      const conclusion = $(`[data-conclusion-for="${id}"]`)?.value ?? "";
      const payload = { status, priority, conclusion };
      if (scoreRaw) payload.score = Number(scoreRaw);
      try {
        await api(`/api/entries/${id}/status`, {
          method: "PATCH",
          body: JSON.stringify(payload),
        });
        await refreshStaff();
      } catch (err) {
        alert(err.message);
      }
    };
  });
  $$("[data-del]").forEach((btn) => {
    btn.onclick = async () => {
      if (!confirm("O‘chirishni tasdiqlaysizmi?")) return;
      try {
        await api(`/api/entries/${btn.dataset.del}`, { method: "DELETE" });
        await refreshStaff();
      } catch (err) {
        alert(err.message);
      }
    };
  });
}

function setStaffLoggedIn(on) {
  $("[data-staff-step='register']").hidden = on;
  $("#staff-workspace").hidden = !on;
}

function wireEvents() {
  $$("[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => showView(btn.dataset.view));
  });
  $("#brand-home")?.addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  $("#use-demo")?.addEventListener("click", async () => {
    try {
      await openGuestPanel(state.meta?.demoPanelCode || "7AINKL");
    } catch (err) {
      alert(err.message);
    }
  });

  $("#guest-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = new FormData(e.target).get("code");
    try {
      await openGuestPanel(String(code || "").trim());
    } catch (err) {
      alert(err.message);
    }
  });

  $("#public-entry-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const note = $("#public-entry-note");
    note.hidden = true;
    const fd = new FormData(e.target);
    const payload = Object.fromEntries(fd.entries());
    try {
      await api(`/api/public/panel/${encodeURIComponent(state.guestCode)}/entries`, {
        method: "POST",
        body: JSON.stringify(payload),
      });
      e.target.reset();
      fillSelect($("#public-kind"), state.meta.kinds, state.meta.kindLabels, "individual");
      fillSelect($("#public-need"), state.meta.needs, state.meta.needLabels, "boshqa");
      fillSelect($("#public-priority"), state.meta.priorities, state.meta.priorityLabels, "oddiy");
      note.textContent = "Yozuv yuborildi.";
      note.classList.remove("error");
      note.hidden = false;
      await openGuestPanel(state.guestCode);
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
      const res = await api("/api/coordinators/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      state.token = res.token;
      localStorage.setItem(TOKEN_KEY, state.token);
      setStaffLoggedIn(true);
      await refreshStaff();
    } catch (err) {
      alert(err.message);
    }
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
    const payload = Object.fromEntries(fd.entries());
    if (!payload.score) delete payload.score;
    else payload.score = Number(payload.score);
    try {
      await api("/api/entries", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      e.target.reset();
      $("#entry-panel-id").value = payload.panelId;
      fillSelect($("#staff-kind"), state.meta.kinds, state.meta.kindLabels, "individual");
      fillSelect($("#staff-need"), state.meta.needs, state.meta.needLabels, "boshqa");
      fillSelect($("#staff-priority"), state.meta.priorities, state.meta.priorityLabels, "oddiy");
      await refreshStaff();
    } catch (err) {
      alert(err.message);
    }
  });

  $("#logout")?.addEventListener("click", () => {
    state.token = "";
    localStorage.removeItem(TOKEN_KEY);
    setStaffLoggedIn(false);
    $("#staff-result").innerHTML = "";
  });
}

async function boot() {
  wireEvents();
  await loadMeta();
  if (state.token) {
    setStaffLoggedIn(true);
    try {
      await refreshStaff();
    } catch {
      state.token = "";
      localStorage.removeItem(TOKEN_KEY);
      setStaffLoggedIn(false);
    }
  }
  showView("home");
}

boot();
