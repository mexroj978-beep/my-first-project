(() => {
  const TOKEN_KEY = "vazifa_teacher_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    teacher: document.getElementById("view-teacher"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    classCode: document.getElementById("class-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    teacherAuth: document.getElementById("teacher-auth"),
    teacherDesk: document.getElementById("teacher-desk"),
    teacherHello: document.getElementById("teacher-hello"),
    logout: document.getElementById("logout"),
    classForm: document.getElementById("class-form"),
    classesList: document.getElementById("classes-list"),
    assignmentForm: document.getElementById("assignment-form"),
    assignClass: document.getElementById("assign-class"),
    assignSubject: document.getElementById("assign-subject"),
    teacherMsg: document.getElementById("teacher-msg"),
  };

  let subjects = [];
  let metaDemo = "7ADEMO";

  function showView(name) {
    Object.entries(views).forEach(([key, node]) => {
      const active = key === name;
      node.hidden = !active;
      if (active) node.setAttribute("data-active", "true");
      else node.removeAttribute("data-active");
    });
    document.querySelectorAll(".nav-link").forEach((btn) => {
      btn.setAttribute("aria-current", btn.dataset.view === name ? "true" : "false");
    });
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  async function api(path, options = {}) {
    const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
    const token = localStorage.getItem(TOKEN_KEY);
    if (token) headers.Authorization = `Bearer ${token}`;
    const res = await fetch(path, { ...options, headers });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.detail || "Xatolik yuz berdi");
    return data;
  }

  function daysUntil(iso) {
    const due = new Date(`${iso}T23:59:59`);
    const now = new Date();
    return Math.ceil((due - now) / (1000 * 60 * 60 * 24));
  }

  function renderAssignments(payload) {
    const { class: cls, assignments } = payload;
    if (!assignments.length) {
      els.parentResult.innerHTML = `
        <div class="class-banner">
          <p>${escapeHtml(cls.school)}</p>
          <h3>${escapeHtml(cls.name)}</h3>
          <p>O‘qituvchi: ${escapeHtml(cls.teacherName)} · Kod: ${escapeHtml(cls.code)}</p>
        </div>
        <p class="hint">Hozircha vazifa yo‘q.</p>`;
      els.parentResult.hidden = false;
      return;
    }

    const items = assignments
      .map((a) => {
        const left = daysUntil(a.dueDate);
        const dueClass = left <= 1 ? "soon" : "";
        const dueLabel =
          left < 0 ? "Muddati o‘tgan" : left === 0 ? "Bugun" : left === 1 ? "Ertaga" : `${left} kun`;
        return `
          <article class="assignment">
            <div class="meta">
              <span class="subject">${escapeHtml(a.subject)}</span>
              <span class="due ${dueClass}">Muddat: ${escapeHtml(a.dueDate)} · ${dueLabel}</span>
            </div>
            <h4>${escapeHtml(a.title)}</h4>
            <p>${escapeHtml(a.description)}</p>
          </article>`;
      })
      .join("");

    els.parentResult.innerHTML = `
      <div class="class-banner">
        <p>${escapeHtml(cls.school)}</p>
        <h3>${escapeHtml(cls.name)}</h3>
        <p>O‘qituvchi: ${escapeHtml(cls.teacherName)} · Kod: ${escapeHtml(cls.code)}</p>
      </div>
      ${items}`;
    els.parentResult.hidden = false;
  }

  function escapeHtml(value) {
    return String(value)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
  }

  function showTeacherMsg(text, isError = false) {
    els.teacherMsg.hidden = false;
    els.teacherMsg.textContent = text;
    els.teacherMsg.classList.toggle("error", isError);
  }

  function fillSubjects() {
    els.assignSubject.innerHTML = subjects
      .map((s) => `<option value="${escapeHtml(s)}">${escapeHtml(s)}</option>`)
      .join("");
  }

  function renderTeacherDesk(me) {
    els.teacherAuth.hidden = true;
    els.teacherDesk.hidden = false;
    els.teacherHello.textContent = `Salom, ${me.teacher.name}`;
    const classes = me.classes || [];
    els.classesList.innerHTML = classes.length
      ? classes
          .map(
            (c) => `
          <div class="class-chip">
            <div>
              <strong>${escapeHtml(c.name)}</strong>
              <div class="hint">${escapeHtml(c.school)}</div>
            </div>
            <code>${escapeHtml(c.code)}</code>
          </div>`
          )
          .join("")
      : `<p class="hint">Hali sinf yo‘q — yuqoridan yarating.</p>`;

    els.assignClass.innerHTML = classes
      .map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.name)} (${escapeHtml(c.code)})</option>`)
      .join("");
    els.assignmentForm.hidden = classes.length === 0;
    fillSubjects();
  }

  async function refreshMe() {
    const token = localStorage.getItem(TOKEN_KEY);
    if (!token) {
      els.teacherAuth.hidden = false;
      els.teacherDesk.hidden = true;
      return;
    }
    try {
      const me = await api("/api/me");
      renderTeacherDesk(me);
    } catch {
      localStorage.removeItem(TOKEN_KEY);
      els.teacherAuth.hidden = false;
      els.teacherDesk.hidden = true;
    }
  }

  document.querySelectorAll("[data-view]").forEach((btn) => {
    btn.addEventListener("click", () => showView(btn.dataset.view));
  });

  document.getElementById("brand-home").addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  els.useDemo.addEventListener("click", () => {
    els.classCode.value = metaDemo;
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.classCode.value.trim();
    try {
      const data = await api(`/api/public/class/${encodeURIComponent(code)}`);
      renderAssignments(data);
    } catch (err) {
      els.parentResult.hidden = false;
      els.parentResult.innerHTML = `<p class="msg error">${escapeHtml(err.message)}</p>`;
    }
  });

  els.registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.registerForm);
    try {
      const data = await api("/api/teachers/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      await refreshMe();
      showTeacherMsg("Kirish muvaffaqiyatli.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    els.teacherMsg.hidden = true;
    refreshMe();
  });

  els.classForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.classForm);
    try {
      const data = await api("/api/classes", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
        }),
      });
      els.classForm.reset();
      await refreshMe();
      showTeacherMsg(`Sinf yaratildi. Kod: ${data.class.code}`);
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.assignmentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.assignmentForm);
    try {
      await api("/api/assignments", {
        method: "POST",
        body: JSON.stringify({
          classId: fd.get("classId"),
          subject: fd.get("subject"),
          title: fd.get("title"),
          description: fd.get("description"),
          dueDate: fd.get("dueDate"),
        }),
      });
      els.assignmentForm.reset();
      // keep class/subject selects usable
      await refreshMe();
      showTeacherMsg("Vazifa joylandi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  async function boot() {
    try {
      const meta = await api("/api/meta");
      subjects = meta.subjects || [];
      metaDemo = meta.demoClassCode || "7ADEMO";
      els.useDemo.textContent = metaDemo;
    } catch {
      subjects = [
        "Matematika",
        "Ona tili",
        "Ingliz tili",
        "Fizika",
        "Kimyo",
        "Biologiya",
        "Tarix",
        "Informatika",
      ];
    }
    const due = els.assignmentForm.querySelector('[name="dueDate"]');
    if (due) {
      const d = new Date();
      d.setDate(d.getDate() + 1);
      due.min = new Date().toISOString().slice(0, 10);
      due.value = d.toISOString().slice(0, 10);
    }
    await refreshMe();
  }

  boot();
})();
