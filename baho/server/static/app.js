(() => {
  const TOKEN_KEY = "baho_teacher_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    teacher: document.getElementById("view-teacher"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    studentCode: document.getElementById("student-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    teacherAuth: document.getElementById("teacher-auth"),
    teacherDesk: document.getElementById("teacher-desk"),
    teacherHello: document.getElementById("teacher-hello"),
    logout: document.getElementById("logout"),
    classForm: document.getElementById("class-form"),
    classesList: document.getElementById("classes-list"),
    studentForm: document.getElementById("student-form"),
    studentClass: document.getElementById("student-class"),
    gradeForm: document.getElementById("grade-form"),
    gradeStudent: document.getElementById("grade-student"),
    gradeSubject: document.getElementById("grade-subject"),
    gradeDate: document.getElementById("grade-date"),
    teacherMsg: document.getElementById("teacher-msg"),
  };

  let subjects = [];
  let metaDemo = "ALI7A";
  let deskCache = null;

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
    if (!res.ok) {
      const detail = data.detail;
      const msg = typeof detail === "string" ? detail : "Xatolik yuz berdi";
      throw new Error(msg);
    }
    return data;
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

  function renderStudentView(payload) {
    const { student, class: cls, grades, average, averagesBySubject } = payload;
    const subjectItems = Object.entries(averagesBySubject || {})
      .map(
        ([subject, avg]) =>
          `<li>${escapeHtml(subject)}: <b>${escapeHtml(avg)}</b></li>`
      )
      .join("");

    const gradeItems = grades.length
      ? grades
          .map(
            (g) => `
          <article class="grade">
            <div class="meta">
              <span class="subject">${escapeHtml(g.subject)}</span>
              <span class="score-badge" data-score="${escapeHtml(g.score)}">${escapeHtml(g.score)}</span>
              <span class="date-label">${escapeHtml(g.date)}</span>
            </div>
            <p>${escapeHtml(g.note || "Izoh yo‘q")}</p>
          </article>`
          )
          .join("")
      : `<p class="hint">Hozircha baho yo‘q.</p>`;

    els.parentResult.innerHTML = `
      <div class="student-banner">
        <p>${escapeHtml(cls.school)} · ${escapeHtml(cls.name)}</p>
        <h3>${escapeHtml(student.name)}</h3>
        <p>O‘qituvchi: ${escapeHtml(cls.teacherName)} · Kod: ${escapeHtml(student.code)}</p>
        <div class="avg-row">
          <div class="avg-pill">
            <span>O‘rtacha</span>
            <strong>${average == null ? "—" : escapeHtml(average)}</strong>
          </div>
        </div>
        ${
          subjectItems
            ? `<ul class="subject-avgs">${subjectItems}</ul>`
            : ""
        }
      </div>
      ${gradeItems}`;
    els.parentResult.hidden = false;
  }

  function fillSubjects() {
    els.gradeSubject.innerHTML = subjects
      .map((s) => `<option value="${escapeHtml(s)}">${escapeHtml(s)}</option>`)
      .join("");
  }

  function renderTeacherDesk(me) {
    deskCache = me;
    els.teacherAuth.hidden = true;
    els.teacherDesk.hidden = false;
    els.teacherHello.textContent = `Salom, ${me.teacher.name}`;
    const classes = me.classes || [];

    els.classesList.innerHTML = classes.length
      ? classes
          .map((c) => {
            const kids = (c.students || [])
              .map((s) => `<li>${escapeHtml(s.name)} · ${escapeHtml(s.code)}</li>`)
              .join("");
            return `
          <div class="class-chip">
            <div>
              <strong>${escapeHtml(c.name)}</strong>
              <div class="hint">${escapeHtml(c.school)} · ${escapeHtml(c.gradesCount)} baho</div>
              <ul class="students-mini">${kids || "<li>O‘quvchi yo‘q</li>"}</ul>
            </div>
            <code>${escapeHtml(c.code)}</code>
          </div>`;
          })
          .join("")
      : `<p class="hint">Hali sinf yo‘q — yuqoridan yarating.</p>`;

    els.studentClass.innerHTML = classes
      .map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.name)}</option>`)
      .join("");

    const allStudents = classes.flatMap((c) =>
      (c.students || []).map((s) => ({ ...s, className: c.name }))
    );
    els.gradeStudent.innerHTML = allStudents
      .map(
        (s) =>
          `<option value="${escapeHtml(s.id)}">${escapeHtml(s.name)} (${escapeHtml(s.className)})</option>`
      )
      .join("");

    els.studentForm.hidden = classes.length === 0;
    els.gradeForm.hidden = allStudents.length === 0;
    fillSubjects();
    if (!els.gradeDate.value) {
      els.gradeDate.value = new Date().toISOString().slice(0, 10);
    }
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
    els.studentCode.value = metaDemo;
    els.parentForm.requestSubmit();
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.studentCode.value.trim();
    try {
      const data = await api(`/api/public/student/${encodeURIComponent(code)}`);
      renderStudentView(data);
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
      showTeacherMsg("Xush kelibsiz!");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    deskCache = null;
    els.teacherAuth.hidden = false;
    els.teacherDesk.hidden = true;
    els.teacherMsg.hidden = true;
  });

  els.classForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.classForm);
    try {
      await api("/api/classes", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
        }),
      });
      els.classForm.reset();
      await refreshMe();
      showTeacherMsg("Sinf yaratildi");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.studentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.studentForm);
    const code = String(fd.get("code") || "").trim();
    try {
      await api("/api/students", {
        method: "POST",
        body: JSON.stringify({
          classId: fd.get("classId"),
          name: fd.get("name"),
          code: code || null,
        }),
      });
      els.studentForm.reset();
      if (deskCache?.classes?.[0]) {
        els.studentClass.value = deskCache.classes[0].id;
      }
      await refreshMe();
      showTeacherMsg("O‘quvchi qo‘shildi");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.gradeForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.gradeForm);
    try {
      await api("/api/grades", {
        method: "POST",
        body: JSON.stringify({
          studentId: fd.get("studentId"),
          subject: fd.get("subject"),
          score: Number(fd.get("score")),
          note: fd.get("note") || "",
          date: fd.get("date"),
        }),
      });
      const keepStudent = fd.get("studentId");
      const keepSubject = fd.get("subject");
      els.gradeForm.reset();
      els.gradeDate.value = new Date().toISOString().slice(0, 10);
      await refreshMe();
      if (keepStudent) els.gradeStudent.value = String(keepStudent);
      if (keepSubject) els.gradeSubject.value = String(keepSubject);
      showTeacherMsg("Baho saqlandi");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  async function boot() {
    try {
      const meta = await api("/api/meta");
      subjects = meta.subjects || [];
      metaDemo = meta.demoStudentCode || "ALI7A";
    } catch {
      subjects = [];
    }
    await refreshMe();
  }

  boot();
})();
