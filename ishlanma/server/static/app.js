const TOKEN_KEY = "ishlanma_token";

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
  const long = entry.isLong ? `<span class="chip warn">Uzun</span>` : "";
  const short = entry.isShort ? `<span class="chip muted">Qisqa</span>` : "";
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
        <input type="number" min="5" max="90" value="${escapeHtml(entry.duration)}" data-duration-for="${entry.id}" aria-label="Davomiylik" />
        <button type="button" class="btn ghost small" data-save-status="${entry.id}">Saqlash</button>
        <button type="button" class="btn ghost small" data-delete="${entry.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="entry">
    <header>
      <h4>${escapeHtml(entry.number)} · ${escapeHtml(entry.title)}</h4>
      <span class="chip">${escapeHtml(entry.statusLabel)}</span>
      <span class="chip muted">${escapeHtml(entry.subjectLabel)}</span>
      <span class="chip muted">${escapeHtml(entry.kindLabel)}</span>
      <span class="chip good">${escapeHtml(entry.durationLabel)}</span>
      ${long}${short}
    </header>
    <p><strong>${escapeHtml(entry.methodLabel)}</strong> · ${escapeHtml(entry.className)} · ${escapeHtml(entry.teacher)}</p>
    <p>${escapeHtml(entry.date || "Sana yo‘q")} · Natija: ${escapeHtml(entry.outcome)}</p>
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
  const d = view.panel;
  box.hidden = false;
  box.innerHTML = `
    <div class="panel-block">
      <h3>${escapeHtml(d.name)}</h3>
      <p class="sub">${escapeHtml(d.school)} · ${escapeHtml(d.className || "—")} · ${escapeHtml(d.term || "—")} · kod <strong>${escapeHtml(d.code)}</strong></p>
      <div class="meta-line">
        <span class="chip">Jami: ${view.plansCount}</span>
        <span class="chip muted">Loyiha: ${view.draftCount}</span>
        <span class="chip muted">Tasdiq: ${view.approvedCount}</span>
        ${
          view.averageDuration != null
            ? `<span class="chip good">O‘rtacha: ${view.averageDuration} daq</span>`
            : ""
        }
      </div>
      <div class="meta-line">${chips(view.kindCounts, view.kindLabels)}</div>
      <div class="entry-list">
        ${view.entries.map((e) => renderEntry(e)).join("") || "<p class='sub'>Hali ishlanma yo‘q.</p>"}
      </div>
    </div>`;
}

function renderStaff(view) {
  const box = $("#staff-result");
  if (!view || !view.panels?.length) {
    box.innerHTML = "<p class='sub'>Hali panel yo‘q — yuqoridan yarating.</p>";
    $("#entry-form").hidden = true;
    return;
  }
  const first = view.panels[0];
  $("#entry-form").hidden = false;
  $("#entry-panel-id").value = first.id;
  box.innerHTML = view.panels
    .map(
      (d) => `
    <div class="panel-block">
      <h3>${escapeHtml(d.name)} <span class="chip muted">${escapeHtml(d.code)}</span></h3>
      <p class="sub">${escapeHtml(d.school)} · ${escapeHtml(d.className || "—")} · ${escapeHtml(d.term || "—")}</p>
      <div class="meta-line">
        <span class="chip">Jami: ${d.plansCount}</span>
        <span class="chip muted">Tekshiruvda: ${d.reviewingCount}</span>
        <span class="chip muted">O‘tkazildi: ${d.deliveredCount}</span>
        ${
          d.averageDuration != null
            ? `<span class="chip good">O‘rtacha: ${d.averageDuration} daq</span>`
            : ""
        }
      </div>
      <div class="meta-line">${chips(d.methodCounts, view.methodLabels)}</div>
      <div class="entry-list">
        ${d.entries.map((e) => renderEntry(e, { staff: true })).join("") || "<p class='sub'>Ishlanma yo‘q.</p>"}
      </div>
    </div>`,
    )
    .join("");

  $$("[data-save-status]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-save-status");
      const status = $(`[data-status-for="${id}"]`)?.value;
      const durationVal = $(`[data-duration-for="${id}"]`)?.value;
      try {
        await api(`/api/entries/${id}/status`, {
          method: "PATCH",
          body: JSON.stringify({
            status,
            duration: durationVal ? Number(durationVal) : null,
          }),
        });
        await loadStaff();
      } catch (err) {
        alert(err.message);
      }
    });
  });

  $$("[data-delete]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-delete");
      if (!confirm("Ishlanmani o‘chirasizmi?")) return;
      try {
        await api(`/api/entries/${id}`, { method: "DELETE" });
        await loadStaff();
      } catch (err) {
        alert(err.message);
      }
    });
  });
}

function fillMetaSelects() {
  const m = state.meta;
  if (!m) return;
  fillSelect($("#public-subject"), m.subjects, m.subjectLabels, "matematika");
  fillSelect($("#public-kind"), m.kinds, m.kindLabels, "asosiy");
  fillSelect($("#public-method"), m.methods, m.methodLabels, "amaliyot");
  fillSelect($("#staff-subject"), m.subjects, m.subjectLabels, "matematika");
  fillSelect($("#staff-kind"), m.kinds, m.kindLabels, "asosiy");
  fillSelect($("#staff-method"), m.methods, m.methodLabels, "amaliyot");
}

async function loadMeta() {
  state.meta = await api("/api/meta");
  fillMetaSelects();
}

async function openGuest(code) {
  const view = await api(`/api/public/panel/${encodeURIComponent(code)}`);
  state.guestCode = code;
  state.guestView = view;
  renderGuest(view);
  $("#public-entry-form").hidden = false;
}

async function loadStaff() {
  if (!state.token) return;
  const view = await api("/api/me");
  state.staffView = view;
  $("#register-form").hidden = true;
  $("#staff-workspace").hidden = false;
  renderStaff(view);
}

function setStaffLoggedOut() {
  state.token = "";
  localStorage.removeItem(TOKEN_KEY);
  state.staffView = null;
  $("#register-form").hidden = false;
  $("#staff-workspace").hidden = true;
  $("#staff-result").innerHTML = "";
  $("#entry-form").hidden = true;
}

function wireEvents() {
  $$("[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => showView(btn.dataset.view));
  });

  $("#brand-home")?.addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  $("#use-demo")?.addEventListener("click", () => {
    $("#panel-code").value = state.meta?.demoPanelCode || "7AISHL";
    $("#guest-form").requestSubmit();
  });

  $("#guest-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = new FormData(e.target).get("code");
    try {
      await openGuest(String(code || "").trim());
    } catch (err) {
      alert(err.message);
    }
  });

  $("#public-entry-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const note = $("#public-entry-note");
    note.hidden = true;
    const fd = new FormData(e.target);
    const payload = {
      title: fd.get("title"),
      kind: fd.get("kind"),
      method: fd.get("method"),
      subject: fd.get("subject"),
      date: fd.get("date") || "",
      className: fd.get("className"),
      teacher: fd.get("teacher"),
      duration: Number(fd.get("duration") || 15),
      outcome: fd.get("outcome"),
      contact: fd.get("contact"),
      notes: fd.get("notes"),
    };
    try {
      await api(`/api/public/panel/${encodeURIComponent(state.guestCode)}/entries`, {
        method: "POST",
        body: JSON.stringify(payload),
      });
      e.target.reset();
      fillMetaSelects();
      note.textContent = "Ishlanma qo‘shildi.";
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
      const res = await api("/api/teachers/register", {
        method: "POST",
        body: JSON.stringify({ name: fd.get("name"), phone: fd.get("phone") }),
      });
      state.token = res.token;
      localStorage.setItem(TOKEN_KEY, state.token);
      await loadStaff();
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
          className: fd.get("className") || "",
          term: fd.get("term") || "",
        }),
      });
      e.target.reset();
      await loadStaff();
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
          kind: fd.get("kind"),
          method: fd.get("method"),
          subject: fd.get("subject"),
          date: fd.get("date") || "",
          className: fd.get("className"),
          teacher: fd.get("teacher"),
          duration: Number(fd.get("duration") || 15),
          outcome: fd.get("outcome"),
          contact: fd.get("contact"),
          notes: fd.get("notes"),
          status: "loyiha",
        }),
      });
      e.target.reset();
      $("#entry-panel-id").value = state.staffView?.panels?.[0]?.id || "";
      fillMetaSelects();
      await loadStaff();
    } catch (err) {
      alert(err.message);
    }
  });

  $("#logout")?.addEventListener("click", () => setStaffLoggedOut());
}

async function boot() {
  wireEvents();
  try {
    await loadMeta();
  } catch (err) {
    console.error(err);
  }
  if (state.token) {
    try {
      await loadStaff();
      showView("staff");
    } catch {
      setStaffLoggedOut();
      showView("home");
    }
  } else {
    showView("home");
  }
}

boot();
