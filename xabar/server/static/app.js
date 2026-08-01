(() => {
  const TOKEN_KEY = "xabar_teacher_token";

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
    postForm: document.getElementById("post-form"),
    postBoard: document.getElementById("post-board"),
    boardsList: document.getElementById("boards-list"),
    teacherMsg: document.getElementById("teacher-msg"),
  };

  let metaDemo = "7AXABR";
  let deskCache = null;
  let categoryLabels = {
    umumiy: "Umumiy",
    tadbir: "Tadbir",
    tatil: "Ta'til",
    muhim: "Muhim",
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

  function formatWhen(iso) {
    try {
      return new Date(iso).toLocaleString("uz-UZ", {
        year: "numeric",
        month: "short",
        day: "numeric",
        hour: "2-digit",
        minute: "2-digit",
      });
    } catch {
      return iso;
    }
  }

  function renderStats(counts) {
    return `
      <div class="stats">
        <span class="stat umumiy">Umumiy: ${counts.umumiy || 0}</span>
        <span class="stat tadbir">Tadbir: ${counts.tadbir || 0}</span>
        <span class="stat tatil">Ta'til: ${counts.tatil || 0}</span>
        <span class="stat muhim">Muhim: ${counts.muhim || 0}</span>
      </div>
    `;
  }

  function renderPosts(posts, { manage = false } = {}) {
    if (!posts.length) {
      return `<p class="empty">Hali e'lon yo‘q.</p>`;
    }
    return `<div class="post-list">${posts
      .map((post) => {
        const label = post.categoryLabel || categoryLabels[post.category] || post.category;
        const actions = manage
          ? `<div class="post-actions">
              <button type="button" class="btn ghost small" data-pin="${escapeHtml(post.id)}">
                ${post.pinned ? "Pinni olish" : "Pinlash"}
              </button>
              <button type="button" class="btn danger small" data-del="${escapeHtml(post.id)}">O‘chirish</button>
            </div>`
          : "";
        return `
          <article class="post cat-${escapeHtml(post.category)} ${post.pinned ? "pinned" : ""}">
            <div class="post-top">
              <h4 class="post-title">${escapeHtml(post.title)}</h4>
              <div class="post-meta">
                ${post.pinned ? `<span class="tag pin">Pin</span>` : ""}
                <span class="tag">${escapeHtml(label)}</span>
              </div>
            </div>
            <p class="post-body">${escapeHtml(post.body)}</p>
            <div class="post-meta">${escapeHtml(formatWhen(post.createdAt))}</div>
            ${actions}
          </article>
        `;
      })
      .join("")}</div>`;
  }

  function renderParentBoard(data) {
    const b = data.board;
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <article class="board-card">
        <header>
          <div>
            <h3>${escapeHtml(b.name)}</h3>
            <p class="board-meta">${escapeHtml(b.school)} · ${escapeHtml(b.teacherName || "O‘qituvchi")}</p>
          </div>
          <span class="code-pill">${escapeHtml(b.code)}</span>
        </header>
        ${renderStats(data.categoryCounts || {})}
        <p class="board-meta">${data.postsCount} ta e'lon · ${data.pinnedCount} ta pinlangan</p>
        ${renderPosts(data.posts || [])}
      </article>
    `;
  }

  function fillBoardSelect(boards) {
    els.postBoard.innerHTML = boards
      .map((b) => `<option value="${escapeHtml(b.id)}">${escapeHtml(b.name)} (${escapeHtml(b.code)})</option>`)
      .join("");
    els.postForm.hidden = boards.length === 0;
  }

  function renderDesk(desk) {
    deskCache = desk;
    els.teacherHello.textContent = `Salom, ${desk.teacher.name}`;
    fillBoardSelect(desk.boards || []);
    if (!desk.boards.length) {
      els.boardsList.innerHTML = `<p class="empty">Avval doska yarating.</p>`;
      return;
    }
    els.boardsList.innerHTML = desk.boards
      .map(
        (board) => `
      <article class="board-card" data-board="${escapeHtml(board.id)}">
        <header>
          <div>
            <h3>${escapeHtml(board.name)}</h3>
            <p class="board-meta">${escapeHtml(board.school)} · kod: <strong>${escapeHtml(board.code)}</strong></p>
          </div>
          <span class="code-pill">${escapeHtml(board.code)}</span>
        </header>
        ${renderStats(board.categoryCounts || {})}
        ${renderPosts(board.posts || [], { manage: true })}
      </article>
    `,
      )
      .join("");
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    if (desk.categoryLabels) categoryLabels = desk.categoryLabels;
    renderDesk(desk);
    els.teacherAuth.hidden = true;
    els.teacherDesk.hidden = false;
  }

  async function loadMeta() {
    try {
      const meta = await api("/api/meta");
      if (meta.demoBoardCode) metaDemo = meta.demoBoardCode;
      if (meta.categoryLabels) categoryLabels = meta.categoryLabels;
      els.useDemo.textContent = metaDemo;
      els.boardCode.placeholder = metaDemo;
    } catch {
      /* ignore */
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
    els.parentForm.requestSubmit();
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.boardCode.value.trim();
    try {
      const data = await api(`/api/public/board/${encodeURIComponent(code)}`);
      renderParentBoard(data);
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
          name: String(fd.get("name") || ""),
          phone: String(fd.get("phone") || ""),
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
          name: String(fd.get("name") || ""),
          school: String(fd.get("school") || ""),
        }),
      });
      els.boardForm.reset();
      await loadDesk();
      showTeacherMsg("Doska yaratildi. Kodni ota-onalarga ulashing.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.postForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.postForm);
    try {
      await api("/api/posts", {
        method: "POST",
        body: JSON.stringify({
          boardId: String(fd.get("boardId") || ""),
          title: String(fd.get("title") || ""),
          body: String(fd.get("body") || ""),
          category: String(fd.get("category") || "umumiy"),
          pinned: fd.get("pinned") === "on",
        }),
      });
      els.postForm.reset();
      if (deskCache?.boards?.[0]) {
        els.postBoard.value = deskCache.boards[0].id;
      }
      await loadDesk();
      showTeacherMsg("E'lon joylandi.");
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  els.boardsList.addEventListener("click", async (e) => {
    const pinBtn = e.target.closest("[data-pin]");
    const delBtn = e.target.closest("[data-del]");
    try {
      if (pinBtn) {
        await api(`/api/posts/${pinBtn.dataset.pin}/pin`, { method: "POST" });
        await loadDesk();
        showTeacherMsg("Pin yangilandi.");
      } else if (delBtn) {
        if (!confirm("E'lonni o‘chirasizmi?")) return;
        await api(`/api/posts/${delBtn.dataset.del}`, { method: "DELETE" });
        await loadDesk();
        showTeacherMsg("E'lon o‘chirildi.");
      }
    } catch (err) {
      showTeacherMsg(err.message, true);
    }
  });

  loadMeta().then(() => {
    if (localStorage.getItem(TOKEN_KEY)) {
      loadDesk().catch(() => localStorage.removeItem(TOKEN_KEY));
    }
  });
})();
