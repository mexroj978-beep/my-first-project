(() => {
  const TOKEN_KEY = "uchrashuv_teacher_token";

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
    meetingForm: document.getElementById("meeting-form"),
    meetingBoard: document.getElementById("meeting-board"),
    boardsList: document.getElementById("boards-list"),
    teacherMsg: document.getElementById("teacher-msg"),
  };

  let metaDemo = "7AUCHR";
  let kindLabels = {
    umumiy: "Umumiy yig‘ilish",
    shaxsiy: "Shaxsiy suhbat",
    fan: "Fan maslahati",
    tarbiya: "Tarbiya",
    imtihon: "Imtihon natijasi",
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
    if (!iso) return "";
    const [y, m, d] = iso.split("-");
    if (!y || !m || !d) return iso;
    return `${d}.${m}.${y}`;
  }

  function renderStats(kindCounts, statusCounts) {
    const kindBits = Object.entries(kindCounts || {})
      .filter(([, n]) => n > 0)
      .map(([k, n]) => {
        const label = kindLabels[k] || k;
        return `<span class="stat">${escapeHtml(label)}: ${n}</span>`;
      })
      .join("");
    const statusBits = `
      <span class="stat">Ochiq: ${statusCounts?.ochiq || 0}</span>
      <span class="stat">Band: ${statusCounts?.band || 0}</span>
      <span class="stat">Bekor: ${statusCounts?.bekor || 0}</span>
    `;
    return `<div class="stats">${statusBits}${kindBits}</div>`;
  }

  function nextStatus(status) {
    if (status === "ochiq") return "band";
    if (status === "band") return "bekor";
    return "ochiq";
  }

  function renderMeeting(meeting, withActions = false) {
    const badgeClass =
      meeting.status === "band" ? "band" : meeting.status === "bekor" ? "bekor" : "";
    const actions = withActions
      ? `<div class="actions">
          <button type="button" class="btn ghost tiny" data-status="${escapeHtml(meeting.id)}" data-next="${nextStatus(meeting.status)}">
            Holat: ${escapeHtml(meeting.statusLabel || meeting.status)}
          </button>
          <button type="button" class="btn ghost tiny" data-del="${escapeHtml(meeting.id)}">O‘chirish</button>
        </div>`
      : "";
    const room = meeting.room ? ` · ${escapeHtml(meeting.room)}` : "";
    const teacher = meeting.teacherName ? ` · ${escapeHtml(meeting.teacherName)}` : "";
    const note = meeting.note
      ? `<p class="meeting-meta">${escapeHtml(meeting.note)}</p>`
      : "";
    return `
      <article class="meeting">
        <div class="meeting-head">
          <p class="meeting-title">${escapeHtml(meeting.title)}</p>
          <span class="badge ${badgeClass}">${escapeHtml(meeting.statusLabel || meeting.status)}</span>
        </div>
        <p class="meeting-when">${escapeHtml(formatDate(meeting.meetDate))} · ${escapeHtml(meeting.meetTime)} · ${meeting.durationMins || 20} daq</p>
        <p class="meeting-meta">${escapeHtml(meeting.kindLabel || meeting.kind)}${room}${teacher}</p>
        ${note}
        ${actions}
      </article>
    `;
  }

  function renderBoard(board, withActions = false) {
    const meetings = (board.meetings || []).map((m) => renderMeeting(m, withActions)).join("");
    const term = board.term ? ` · ${escapeHtml(board.term)}` : "";
    return `
      <article class="board-card">
        <h3>${escapeHtml(board.name || board.board?.name || "")}</h3>
        <p class="meta">${escapeHtml(board.school || "")}${term}</p>
        <span class="code-pill">${escapeHtml(board.code || "")}</span>
        ${renderStats(board.kindCounts, board.statusCounts)}
        <div class="meeting-list">${meetings || "<p class='meta'>Hali uchrashuv yo‘q.</p>"}</div>
      </article>
    `;
  }

  function renderParentResult(data) {
    const board = {
      ...data.board,
      meetings: data.meetings,
      kindCounts: data.kindCounts,
      statusCounts: data.statusCounts,
    };
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = renderBoard(board, false);
  }

  function fillBoardSelect(boards) {
    els.meetingBoard.innerHTML = boards
      .map(
        (b) =>
          `<option value="${escapeHtml(b.id)}">${escapeHtml(b.name)} (${escapeHtml(b.code)})</option>`
      )
      .join("");
  }

  async function loadTeacherDesk() {
    const data = await api("/api/me");
    els.teacherAuth.hidden = true;
    els.teacherDesk.hidden = false;
    els.teacherHello.textContent = `Salom, ${data.teacher.name}`;
    fillBoardSelect(data.boards || []);
    els.boardsList.innerHTML = (data.boards || [])
      .map((b) => renderBoard(b, true))
      .join("") || "<p class='meta'>Hali jadval yo‘q. Yuqoridan yarating.</p>";

    els.boardsList.querySelectorAll("[data-status]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        try {
          await api(`/api/meetings/${btn.dataset.status}/status`, {
            method: "PATCH",
            body: JSON.stringify({ status: btn.dataset.next }),
          });
          showTeacherMsg("Holat yangilandi");
          await loadTeacherDesk();
        } catch (err) {
          showTeacherMsg(err.message, true);
        }
      });
    });

    els.boardsList.querySelectorAll("[data-del]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (!confirm("Uchrashuvni o‘chirasizmi?")) return;
        try {
          await api(`/api/meetings/${btn.dataset.del}`, { method: "DELETE" });
          showTeacherMsg("Uchrashuv o‘chirildi");
          await loadTeacherDesk();
        } catch (err) {
          showTeacherMsg(err.message, true);
        }
      });
    });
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
    els.parentForm.requestSubmit();
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.boardCode.value.trim();
    try {
      const data = await api(`/api/public/board/${encodeURIComponent(code)}`);
      renderParentResult(data);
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
      showTeacherMsg("Ro‘yxatdan o‘tildi");
      await loadTeacherDesk();
    } catch (err) {
      showTeacherMsg(err.message, true);
      els.teacherMsg.hidden = false;
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    els.teacherDesk.hidden = true;
    els.teacherAuth.hidden = false;
    els.boardsList.innerHTML = "";
    els.teacherMsg.hidden = true;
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
          term: fd.get("term") || "",
        }),
      });
      els.boardForm.reset();
      showTeacherMsg("Jadval yaratildi");
      await loadTeacherDesk();
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.meetingForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.meetingForm);
    try {
      await api("/api/meetings", {
        method: "POST",
        body: JSON.stringify({
          boardId: fd.get("boardId"),
          title: fd.get("title"),
          kind: fd.get("kind"),
          meetDate: fd.get("meetDate"),
          meetTime: String(fd.get("meetTime")).slice(0, 5),
          durationMins: Number(fd.get("durationMins") || 20),
          room: fd.get("room") || "",
          teacherName: fd.get("teacherName") || "",
          status: fd.get("status"),
          note: fd.get("note") || "",
        }),
      });
      const boardId = fd.get("boardId");
      els.meetingForm.reset();
      if (boardId) els.meetingBoard.value = boardId;
      showTeacherMsg("Uchrashuv qo‘shildi");
      await loadTeacherDesk();
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoBoardCode || "7AUCHR";
      kindLabels = meta.kindLabels || kindLabels;
      els.boardCode.placeholder = metaDemo;
      els.useDemo.textContent = metaDemo;
    } catch {
      /* ignore */
    }
    if (localStorage.getItem(TOKEN_KEY)) {
      try {
        await loadTeacherDesk();
      } catch {
        localStorage.removeItem(TOKEN_KEY);
      }
    }
  }

  boot();
})();
