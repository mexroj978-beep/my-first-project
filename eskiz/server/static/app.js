(() => {
  const TOKEN_KEY = "eskiz_teacher_token";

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
    lessonForm: document.getElementById("lesson-form"),
    lessonClass: document.getElementById("lesson-class"),
    lessonDay: document.getElementById("lesson-day"),
    lessonPeriod: document.getElementById("lesson-period"),
    lessonSubject: document.getElementById("lesson-subject"),
    teacherMsg: document.getElementById("teacher-msg"),
  };

  let metaDemo = "7AESKZ";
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

  function renderSchedule(payload) {
    const { class: cls, days, periods, grid, lessonsCount } = payload;
    const head = days.map((day) => `<th>${escapeHtml(day)}</th>`).join("");
    const rows = periods
      .map((period) => {
        const cells = days
          .map((day) => {
            const cell = grid[day]?.[String(period)];
            if (!cell) return "<td></td>";
            return `<td class="filled" style="animation-delay:${period * 40}ms">
              <span class="subject">${escapeHtml(cell.subject)}</span>
              <span class="room">${escapeHtml(cell.room)}</span>
            </td>`;
          })
          .join("");
        return `<tr><th>${period}-soat</th>${cells}</tr>`;
      })
      .join("");

    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <div class="result-head">
        <h3>${escapeHtml(cls.name)} · ${escapeHtml(cls.school)}</h3>
        <p>Kod: <strong>${escapeHtml(cls.code)}</strong> · O‘qituvchi: ${escapeHtml(cls.teacherName || "—")} · ${lessonsCount} dars</p>
      </div>
      <div class="schedule-wrap">
        <table class="schedule">
          <thead><tr><th></th>${head}</tr></thead>
          <tbody>${rows}</tbody>
        </table>
      </div>
    `;
  }

  function fillSelect(select, items, mapLabel = (v) => v, mapValue = (v) => v) {
    select.innerHTML = items
      .map((item) => `<option value="${escapeHtml(mapValue(item))}">${escapeHtml(mapLabel(item))}</option>`)
      .join("");
  }

  function renderDesk(desk) {
    deskCache = desk;
    els.teacherHello.textContent = `Salom, ${desk.teacher.name}`;
    els.teacherAuth.hidden = true;
    els.teacherDesk.hidden = false;
    els.lessonForm.hidden = desk.classes.length === 0;

    fillSelect(els.lessonDay, desk.days);
    fillSelect(
      els.lessonPeriod,
      desk.periods,
      (p) => `${p}-soat`,
      (p) => String(p),
    );
    fillSelect(els.lessonSubject, desk.subjects);
    fillSelect(
      els.lessonClass,
      desk.classes,
      (c) => `${c.name} (${c.code})`,
      (c) => c.id,
    );

    if (!desk.classes.length) {
      els.classesList.innerHTML = "<p class='hint'>Hali sinf yo‘q — yuqoridan yarating.</p>";
      return;
    }

    els.classesList.innerHTML = desk.classes
      .map((cls) => {
        const lessons = (cls.lessons || [])
          .map(
            (lesson) => `<li>
              <span>${escapeHtml(lesson.day)} · ${lesson.period}-soat · <strong>${escapeHtml(lesson.subject)}</strong> · ${escapeHtml(lesson.room)}</span>
              <button type="button" class="btn danger" data-delete="${escapeHtml(lesson.id)}">O‘chirish</button>
            </li>`,
          )
          .join("");
        return `<article class="class-block">
          <h4>${escapeHtml(cls.name)}</h4>
          <p class="class-meta">${escapeHtml(cls.school)} · Kod: <strong>${escapeHtml(cls.code)}</strong> · ${cls.lessonsCount} dars</p>
          <ul class="lesson-list">${lessons || "<li>Hali dars qo‘shilmagan</li>"}</ul>
        </article>`;
      })
      .join("");
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    renderDesk(desk);
  }

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoClassCode || metaDemo;
      els.useDemo.textContent = metaDemo;
      els.classCode.placeholder = metaDemo;
    } catch {
      /* ignore offline meta */
    }

    if (localStorage.getItem(TOKEN_KEY)) {
      try {
        await loadDesk();
      } catch {
        localStorage.removeItem(TOKEN_KEY);
      }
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
      const payload = await api(`/api/public/class/${encodeURIComponent(code)}`);
      renderSchedule(payload);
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
        body: JSON.stringify({ name: fd.get("name"), phone: fd.get("phone") }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      await loadDesk();
      showTeacherMsg("Kirish muvaffaqiyatli");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    deskCache = null;
    els.teacherDesk.hidden = true;
    els.teacherAuth.hidden = false;
    els.teacherMsg.hidden = true;
    els.registerForm.reset();
  });

  els.classForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.classForm);
    try {
      await api("/api/classes", {
        method: "POST",
        body: JSON.stringify({ name: fd.get("name"), school: fd.get("school") }),
      });
      els.classForm.reset();
      await loadDesk();
      showTeacherMsg("Sinf yaratildi");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.lessonForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.lessonForm);
    try {
      await api("/api/lessons", {
        method: "POST",
        body: JSON.stringify({
          classId: fd.get("classId"),
          day: fd.get("day"),
          period: Number(fd.get("period")),
          subject: fd.get("subject"),
          room: fd.get("room"),
        }),
      });
      els.lessonForm.elements.room.value = "";
      await loadDesk();
      showTeacherMsg("Dars qo‘shildi");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.classesList.addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-delete]");
    if (!btn) return;
    try {
      await api(`/api/lessons/${btn.dataset.delete}`, { method: "DELETE" });
      await loadDesk();
      showTeacherMsg("Dars o‘chirildi");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  boot();
})();
