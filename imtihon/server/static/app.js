(() => {
  const TOKEN_KEY = "imtihon_teacher_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    teacher: document.getElementById("view-teacher"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    boardCode: document.getElementById("board-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    teacherAuth: document.getElementById("teacher-auth"),
    teacherDesk: document.getElementById("teacher-desk"),
    teacherHello: document.getElementById("teacher-hello"),
    logout: document.getElementById("logout"),
    boardForm: document.getElementById("board-form"),
    examForm: document.getElementById("exam-form"),
    examBoard: document.getElementById("exam-board"),
    boardsList: document.getElementById("boards-list"),
    teacherMsg: document.getElementById("teacher-msg"),
  };

  let metaDemo = "7AIMTN";
  let typeLabels = {
    yozma: "Yozma",
    ogzaki: "Og‘zaki",
    test: "Test",
    amaliy: "Amaliy",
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

  function formatDate(iso) {
    if (!iso) return "";
    const [y, m, d] = iso.split("-");
    if (!y || !m || !d) return iso;
    return `${d}.${m}.${y}`;
  }

  function showTeacherMsg(text, isError = false) {
    els.teacherMsg.hidden = false;
    els.teacherMsg.textContent = text;
    els.teacherMsg.classList.toggle("error", isError);
  }

  function renderStats(typeCounts, statusCounts) {
    const typeBits = Object.entries(typeCounts || {})
      .filter(([, n]) => n > 0)
      .map(([t, n]) => `<span class="stat">${escapeHtml(typeLabels[t] || t)}: ${n}</span>`)
      .join("");
    const statusBits = `
      <span class="stat">Reja: ${statusCounts?.rejalashtirilgan || 0}</span>
      <span class="stat">Yakunlangan: ${statusCounts?.yakunlangan || 0}</span>
    `;
    return `<div class="stats">${statusBits}${typeBits}</div>`;
  }

  function renderExam(exam, withActions = false) {
    const statusClass = exam.isUpcoming ? "busy" : "done";
    const actions = withActions
      ? `<div class="exam-actions">
          <button type="button" class="btn ghost tiny" data-toggle="${escapeHtml(exam.id)}" data-status="${exam.status === "rejalashtirilgan" ? "yakunlangan" : "rejalashtirilgan"}">
            ${exam.status === "rejalashtirilgan" ? "Yakunlash" : "Qayta ochish"}
          </button>
          <button type="button" class="btn ghost tiny" data-delete="${escapeHtml(exam.id)}">O‘chirish</button>
        </div>`
      : "";
    return `
      <article class="exam">
        <div class="exam-top">
          <h4 class="exam-title">${escapeHtml(exam.subject)} · ${escapeHtml(exam.klass)}</h4>
          <span class="pill ${statusClass}">${escapeHtml(exam.statusLabel || exam.status)}</span>
        </div>
        <p class="exam-meta">
          ${escapeHtml(formatDate(exam.examDate))}
          · <span class="pill type">${escapeHtml(exam.typeLabel || exam.examType)}</span>
          ${exam.room ? ` · xona ${escapeHtml(exam.room)}` : ""}
        </p>
        ${exam.note ? `<p class="exam-note">${escapeHtml(exam.note)}</p>` : ""}
        ${actions}
      </article>
    `;
  }

  function renderParentView(data) {
    const exams = (data.exams || []).map((e) => renderExam(e)).join("") || "<p class=\"exam-note\">Hali imtihon yo‘q.</p>";
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <div class="board-head">
        <h3>${escapeHtml(data.board.name)}</h3>
        <p class="board-meta">${escapeHtml(data.board.school)} · kod <span class="code-chip">${escapeHtml(data.board.code)}</span>${data.board.teacherName ? ` · ${escapeHtml(data.board.teacherName)}` : ""}</p>
      </div>
      ${renderStats(data.typeCounts, data.statusCounts)}
      <div class="exam-list">${exams}</div>
    `;
  }

  function fillBoardSelect(boards) {
    els.examBoard.innerHTML = boards
      .map((b) => `<option value="${escapeHtml(b.id)}">${escapeHtml(b.name)} (${escapeHtml(b.code)})</option>`)
      .join("");
    els.examForm.querySelector("button[type=submit]").disabled = boards.length === 0;
  }

  function renderDesk(desk) {
    els.teacherHello.textContent = `Salom, ${desk.teacher.name}`;
    fillBoardSelect(desk.boards || []);
    if (desk.typeLabels) typeLabels = desk.typeLabels;

    els.boardsList.innerHTML = (desk.boards || [])
      .map((board) => {
        const exams = (board.exams || []).map((e) => renderExam(e, true)).join("") || "<p class=\"exam-note\">Hali imtihon yo‘q.</p>";
        return `
          <section class="board-block">
            <h3>${escapeHtml(board.name)}</h3>
            <p class="board-meta">${escapeHtml(board.school)} · kod <span class="code-chip">${escapeHtml(board.code)}</span> · ${board.examsCount} imtihon · ${board.upcomingCount} yaqin</p>
            ${renderStats(board.typeCounts, board.statusCounts)}
            <div class="exam-list">${exams}</div>
          </section>
        `;
      })
      .join("") || "<p class=\"exam-note\">Avval imtihon doskasini yarating.</p>";
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    els.teacherAuth.hidden = true;
    els.teacherDesk.hidden = false;
    renderDesk(desk);
  }

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoBoardCode || metaDemo;
      if (meta.typeLabels) typeLabels = meta.typeLabels;
      els.useDemo.textContent = metaDemo;
      els.boardCode.placeholder = metaDemo;
    } catch {
      /* offline boot ok */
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
    els.boardCode.value = metaDemo;
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.boardCode.value.trim();
    try {
      const data = await api(`/api/public/board/${encodeURIComponent(code)}`);
      renderParentView(data);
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
    els.teacherDesk.hidden = true;
    els.teacherAuth.hidden = false;
    els.teacherMsg.hidden = true;
    els.registerForm.reset();
  });

  els.boardForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.boardForm);
    try {
      await api("/api/boards", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
        }),
      });
      els.boardForm.reset();
      await loadDesk();
      showTeacherMsg("Imtihon doskasi yaratildi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.examForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.examForm);
    try {
      await api("/api/exams", {
        method: "POST",
        body: JSON.stringify({
          boardId: fd.get("boardId"),
          subject: fd.get("subject"),
          klass: fd.get("klass"),
          examDate: fd.get("examDate"),
          examType: fd.get("examType"),
          status: fd.get("status"),
          room: fd.get("room") || "",
          note: fd.get("note") || "",
        }),
      });
      const boardId = fd.get("boardId");
      els.examForm.reset();
      if (boardId) els.examBoard.value = boardId;
      await loadDesk();
      showTeacherMsg("Imtihon qo‘shildi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.boardsList.addEventListener("click", async (e) => {
    const toggleBtn = e.target.closest("[data-toggle]");
    const deleteBtn = e.target.closest("[data-delete]");
    try {
      if (toggleBtn) {
        await api(`/api/exams/${toggleBtn.dataset.toggle}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: toggleBtn.dataset.status }),
        });
        await loadDesk();
        showTeacherMsg("Holat yangilandi.");
      } else if (deleteBtn) {
        await api(`/api/exams/${deleteBtn.dataset.delete}`, { method: "DELETE" });
        await loadDesk();
        showTeacherMsg("Imtihon o‘chirildi.");
      }
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  boot();
})();
