const TOKEN_KEY = "daftar_token";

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
  const grade =
    entry.hasGrade || entry.grade
      ? `<span class="chip good">Baho: ${escapeHtml(entry.grade)}</span>`
      : "";
  const low = entry.isLowGrade ? `<span class="chip warn">Past</span>` : "";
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
        <select data-grade-for="${entry.id}">
          <option value="">Baho —</option>
          ${[1, 2, 3, 4, 5]
            .map(
              (g) =>
                `<option value="${g}" ${
                  String(entry.grade) === String(g) ? "selected" : ""
                }>${g}</option>`,
            )
            .join("")}
        </select>
        <button type="button" class="btn ghost small" data-save-status="${entry.id}">Saqlash</button>
        <button type="button" class="btn ghost small" data-delete="${entry.id}">O‘chirish</button>
      </div>`
    : "";

  return `<article class="entry">
    <header>
      <h4>${escapeHtml(entry.number)} · ${escapeHtml(entry.title)}</h4>
      <span class="chip">${escapeHtml(entry.statusLabel)}</span>
      <span class="chip muted">${escapeHtml(entry.subjectLabel)}</span>
      <span class="chip muted">${escapeHtml(entry.markKindLabel)}</span>
      ${grade}${low}
    </header>
    <p><strong>${escapeHtml(entry.student)}</strong> · ${escapeHtml(entry.className)} · ${escapeHtml(entry.hourLabel)}</p>
    <p>${escapeHtml(entry.date || "Sana yo‘q")} · ${escapeHtml(entry.teacher)}</p>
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
  const d = view.daftar;
  box.hidden = false;
  box.innerHTML = `
    <div class="daftar-block">
      <h3>${escapeHtml(d.name)}</h3>
      <p class="sub">${escapeHtml(d.school)} · ${escapeHtml(d.className || "—")} · ${escapeHtml(d.term || "—")} · kod <strong>${escapeHtml(d.code)}</strong></p>
      <div class="meta-line">
        <span class="chip">Jami: ${view.recordsCount}</span>
        <span class="chip muted">Yozildi: ${view.writtenCount}</span>
        <span class="chip muted">Tasdiq: ${view.confirmedCount}</span>
        ${
          view.averageGrade != null
            ? `<span class="chip good">O‘rtacha: ${view.averageGrade}</span>`
            : ""
        }
      </div>
      <div class="meta-line">${chips(view.subjectCounts, view.subjectLabels)}</div>
      <div class="entry-list">
        ${view.entries.map((e) => renderEntry(e)).join("") || "<p class='sub'>Hali yozuv yo‘q.</p>"}
      </div>
    </div>`;
}

function renderStaff(view) {
  const box = $("#staff-result");
  if (!view || !view.daftars?.length) {
    box.innerHTML = "<p class='sub'>Hali daftar yo‘q — yuqoridan yarating.</p>";
    $("#entry-form").hidden = true;
    return;
  }
  const first = view.daftars[0];
  $("#entry-form").hidden = false;
  $("#entry-daftar-id").value = first.id;
  box.innerHTML = view.daftars
    .map(
      (d) => `
    <div class="daftar-block">
      <h3>${escapeHtml(d.name)} <span class="chip muted">${escapeHtml(d.code)}</span></h3>
      <p class="sub">${escapeHtml(d.school)} · ${escapeHtml(d.className || "—")} · ${escapeHtml(d.term || "—")}</p>
      <div class="meta-line">
        <span class="chip">Jami: ${d.recordsCount}</span>
        <span class="chip muted">Yozildi: ${d.writtenCount}</span>
        <span class="chip muted">Tekshirildi: ${d.checkedCount}</span>
        ${
          d.averageGrade != null
            ? `<span class="chip good">O‘rtacha: ${d.averageGrade}</span>`
            : ""
        }
      </div>
      <div class="meta-line">${chips(d.markKindCounts, view.markKindLabels)}</div>
      <div class="entry-list">
        ${d.entries.map((e) => renderEntry(e, { staff: true })).join("") || "<p class='sub'>Yozuv yo‘q.</p>"}
      </div>
    </div>`,
    )
    .join("");

  $$("[data-save-status]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-save-status");
      const status = $(`[data-status-for="${id}"]`)?.value;
      const gradeVal = $(`[data-grade-for="${id}"]`)?.value;
      try {
        await api(`/api/entries/${id}/status`, {
          method: "PATCH",
          body: JSON.stringify({
            status,
            grade: gradeVal ? Number(gradeVal) : null,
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
      if (!confirm("Yozuvni o‘chirasizmi?")) return;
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
  fillSelect($("#public-mark-kind"), m.markKinds, m.markKindLabels, "joriy");
  fillSelect($("#public-hour"), m.hours, m.hourLabels, "1");
  fillSelect($("#staff-subject"), m.subjects, m.subjectLabels, "matematika");
  fillSelect($("#staff-mark-kind"), m.markKinds, m.markKindLabels, "joriy");
  fillSelect($("#staff-hour"), m.hours, m.hourLabels, "1");
}

async function loadMeta() {
  state.meta = await api("/api/meta");
  fillMetaSelects();
}

async function openGuest(code) {
  const view = await api(`/api/public/daftar/${encodeURIComponent(code)}`);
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
    $("#daftar-code").value = state.meta?.demoDaftarCode || "7ADAFT";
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
    const gradeVal = fd.get("grade");
    const payload = {
      title: fd.get("title"),
      subject: fd.get("subject"),
      markKind: fd.get("markKind"),
      hour: fd.get("hour"),
      date: fd.get("date") || "",
      student: fd.get("student"),
      className: fd.get("className"),
      teacher: fd.get("teacher"),
      grade: gradeVal ? Number(gradeVal) : null,
      contact: fd.get("contact"),
      notes: fd.get("notes"),
    };
    try {
      await api(`/api/public/daftar/${encodeURIComponent(state.guestCode)}/entries`, {
        method: "POST",
        body: JSON.stringify(payload),
      });
      e.target.reset();
      fillMetaSelects();
      note.textContent = "Yozuv qo‘shildi.";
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

  $("#daftar-form")?.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(e.target);
    try {
      await api("/api/daftars", {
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
    const gradeVal = fd.get("grade");
    try {
      await api("/api/entries", {
        method: "POST",
        body: JSON.stringify({
          daftarId: fd.get("daftarId"),
          number: fd.get("number") || "",
          title: fd.get("title"),
          subject: fd.get("subject"),
          markKind: fd.get("markKind"),
          hour: fd.get("hour"),
          date: fd.get("date") || "",
          student: fd.get("student"),
          className: fd.get("className"),
          teacher: fd.get("teacher"),
          grade: gradeVal ? Number(gradeVal) : null,
          contact: fd.get("contact"),
          notes: fd.get("notes"),
          status: "yozildi",
        }),
      });
      e.target.reset();
      $("#entry-daftar-id").value = state.staffView?.daftars?.[0]?.id || "";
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
