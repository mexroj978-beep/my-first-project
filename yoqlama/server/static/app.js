(() => {
  const TOKEN_KEY = "yoqlama_teacher_token";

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
    studentForm: document.getElementById("student-form"),
    studentClass: document.getElementById("student-class"),
    attendanceForm: document.getElementById("attendance-form"),
    attClass: document.getElementById("att-class"),
    attDate: document.getElementById("att-date"),
    attMarks: document.getElementById("att-marks"),
    teacherMsg: document.getElementById("teacher-msg"),
  };

  let metaDemo = "7AYQMA";
  let deskCache = null;
  let statusLabels = {
    keldi: "Keldi",
    kelmadi: "Kelmadi",
    kechikdi: "Kechikdi",
  };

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

  function formatDate(iso) {
    try {
      return new Date(`${iso}T00:00:00`).toLocaleDateString("uz-UZ", {
        weekday: "short",
        year: "numeric",
        month: "short",
        day: "numeric",
      });
    } catch {
      return iso;
    }
  }

  function renderStats(totals) {
    return `
      <div class="stats">
        <span class="stat keldi">Keldi: ${totals.keldi || 0}</span>
        <span class="stat kelmadi">Kelmadi: ${totals.kelmadi || 0}</span>
        <span class="stat kechikdi">Kechikdi: ${totals.kechikdi || 0}</span>
      </div>
    `;
  }

  function renderAttendance(payload) {
    const { class: cls, days, totals, studentsCount, recordsCount } = payload;
    const dayHtml = (days || [])
      .map((day, idx) => {
        const marks = (day.marks || [])
          .map(
            (m) => `<li>
              <span>${m.number}. ${escapeHtml(m.name)}</span>
              <span class="badge ${escapeHtml(m.status)}">${escapeHtml(m.statusLabel)}</span>
            </li>`,
          )
          .join("");
        return `
          <div class="day-block" style="animation-delay:${idx * 40}ms">
            <h4>${escapeHtml(formatDate(day.date))}</h4>
            ${renderStats(day.counts)}
            <ul class="day-list">${marks || "<li>Belgi yo‘q</li>"}</ul>
          </div>
        `;
      })
      .join("");

    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <div class="result-head">
        <h3>${escapeHtml(cls.name)} · ${escapeHtml(cls.school)}</h3>
        <p>Kod: <strong>${escapeHtml(cls.code)}</strong> · O‘qituvchi: ${escapeHtml(cls.teacherName || "—")} · ${studentsCount} o‘quvchi · ${recordsCount} belgi</p>
      </div>
      ${renderStats(totals || {})}
      ${dayHtml || "<p class='hint'>Hali yo‘qlama yo‘q.</p>"}
    `;
  }

  function fillSelect(select, items, mapLabel = (v) => v, mapValue = (v) => v) {
    select.innerHTML = items
      .map((item) => `<option value="${escapeHtml(mapValue(item))}">${escapeHtml(mapLabel(item))}</option>`)
      .join("");
  }

  function renderMarksForClass(classId) {
    const cls = (deskCache?.classes || []).find((c) => c.id === classId);
    if (!cls || !cls.students?.length) {
      els.attMarks.innerHTML = "<p class='hint'>Avval o‘quvchi qo‘shing.</p>";
      return;
    }
    const statuses = deskCache.statuses || Object.keys(statusLabels);
    els.attMarks.innerHTML = cls.students
      .map(
        (student, idx) => `
        <div class="mark-row" style="animation-delay:${idx * 30}ms">
          <span>${student.number}. ${escapeHtml(student.name)}</span>
          <select data-student="${escapeHtml(student.id)}" required>
            ${statuses
              .map(
                (st) =>
                  `<option value="${escapeHtml(st)}" ${st === "keldi" ? "selected" : ""}>${escapeHtml(statusLabels[st] || st)}</option>`,
              )
              .join("")}
          </select>
        </div>
      `,
      )
      .join("");
  }

  function renderDesk(desk) {
    deskCache = desk;
    if (desk.statusLabels) statusLabels = desk.statusLabels;
    els.teacherHello.textContent = `Salom, ${desk.teacher.name}`;
    els.teacherAuth.hidden = true;
    els.teacherDesk.hidden = false;
    const hasClasses = desk.classes.length > 0;
    els.studentForm.hidden = !hasClasses;
    els.attendanceForm.hidden = !hasClasses;
    if (desk.today) els.attDate.value = desk.today;

    fillSelect(
      els.studentClass,
      desk.classes,
      (c) => `${c.name} (${c.code})`,
      (c) => c.id,
    );
    fillSelect(
      els.attClass,
      desk.classes,
      (c) => `${c.name} (${c.code})`,
      (c) => c.id,
    );

    if (!hasClasses) {
      els.classesList.innerHTML = "<p class='hint'>Hali sinf yo‘q — yuqoridan yarating.</p>";
      return;
    }

    renderMarksForClass(els.attClass.value);

    els.classesList.innerHTML = desk.classes
      .map((cls) => {
        const students = (cls.students || [])
          .map(
            (s) => `<li>
              <span>${s.number}. ${escapeHtml(s.name)}</span>
              <button type="button" class="btn danger" data-delete-student="${escapeHtml(s.id)}">O‘chirish</button>
            </li>`,
          )
          .join("");
        return `
          <article class="class-block">
            <h4>${escapeHtml(cls.name)}</h4>
            <p class="class-meta">${escapeHtml(cls.school)} · Kod: <strong>${escapeHtml(cls.code)}</strong> · ${cls.studentsCount} o‘quvchi · ${cls.recordsCount} belgi</p>
            ${renderStats(cls.totals || {})}
            <ul class="student-list">${students || "<li>O‘quvchi yo‘q</li>"}</ul>
          </article>
        `;
      })
      .join("");
  }

  async function loadDesk() {
    const token = localStorage.getItem(TOKEN_KEY);
    if (!token) {
      els.teacherAuth.hidden = false;
      els.teacherDesk.hidden = true;
      return;
    }
    try {
      const desk = await api("/api/me");
      renderDesk(desk);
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
    els.parentForm.requestSubmit();
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.classCode.value.trim();
    try {
      const data = await api(`/api/public/class/${encodeURIComponent(code)}`);
      renderAttendance(data);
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
      await loadDesk();
      showTeacherMsg("Ro‘yxatdan o‘tdingiz.");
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
      await loadDesk();
      showTeacherMsg("Sinf yaratildi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.studentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.studentForm);
    const numberRaw = String(fd.get("number") || "").trim();
    const payload = {
      classId: fd.get("classId"),
      name: fd.get("name"),
    };
    if (numberRaw) payload.number = Number(numberRaw);
    try {
      await api("/api/students", {
        method: "POST",
        body: JSON.stringify(payload),
      });
      els.studentForm.reset();
      if (payload.classId) els.studentClass.value = payload.classId;
      await loadDesk();
      showTeacherMsg("O‘quvchi qo‘shildi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.attClass.addEventListener("change", () => {
    renderMarksForClass(els.attClass.value);
  });

  els.attendanceForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const selects = [...els.attMarks.querySelectorAll("select[data-student]")];
    if (!selects.length) {
      showTeacherMsg("Avval o‘quvchi qo‘shing.", true);
      return;
    }
    const marks = selects.map((sel) => ({
      studentId: sel.dataset.student,
      status: sel.value,
    }));
    try {
      await api("/api/attendance", {
        method: "POST",
        body: JSON.stringify({
          classId: els.attClass.value,
          date: els.attDate.value,
          marks,
        }),
      });
      await loadDesk();
      showTeacherMsg("Yo‘qlama saqlandi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.classesList.addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-delete-student]");
    if (!btn) return;
    try {
      await api(`/api/students/${btn.dataset.deleteStudent}`, { method: "DELETE" });
      await loadDesk();
      showTeacherMsg("O‘quvchi o‘chirildi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  api("/api/meta")
    .then((meta) => {
      metaDemo = meta.demoClassCode || metaDemo;
      if (meta.statusLabels) statusLabels = meta.statusLabels;
    })
    .catch(() => {});

  loadDesk();
})();
