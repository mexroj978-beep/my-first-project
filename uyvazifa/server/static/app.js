(() => {
  const TOKEN_KEY = "uyvazifa_token";

  const views = {
    home: document.getElementById("view-home"),
    guest: document.getElementById("view-guest"),
    staff: document.getElementById("view-staff"),
  };

  const guestForm = document.getElementById("guest-form");
  const guestResult = document.getElementById("guest-result");
  const boardCodeInput = document.getElementById("board-code");
  const useDemo = document.getElementById("use-demo");

  const registerForm = document.getElementById("register-form");
  const staffAuth = document.getElementById("staff-auth");
  const staffBoard = document.getElementById("staff-board");
  const staffHello = document.getElementById("staff-hello");
  const staffMsg = document.getElementById("staff-msg");
  const boardForm = document.getElementById("board-form");
  const entryForm = document.getElementById("entry-form");
  const entryBoard = document.getElementById("entry-board");
  const boardsList = document.getElementById("boards-list");
  const logoutBtn = document.getElementById("logout");

  let meta = null;
  let meData = null;

  function token() {
    return localStorage.getItem(TOKEN_KEY) || "";
  }

  function setToken(value) {
    if (value) localStorage.setItem(TOKEN_KEY, value);
    else localStorage.removeItem(TOKEN_KEY);
  }

  function showView(name) {
    Object.entries(views).forEach(([key, el]) => {
      if (!el) return;
      const active = key === name;
      el.hidden = !active;
      if (active) el.dataset.active = "true";
      else delete el.dataset.active;
    });
    document.querySelectorAll(".nav-link").forEach((btn) => {
      btn.setAttribute(
        "aria-current",
        btn.dataset.view === name ? "true" : "false",
      );
    });
  }

  async function api(path, options = {}) {
    const headers = { ...(options.headers || {}) };
    if (options.body && !headers["Content-Type"]) {
      headers["Content-Type"] = "application/json";
    }
    const t = token();
    if (t) headers.Authorization = `Bearer ${t}`;
    const res = await fetch(path, { ...options, headers });
    let data = null;
    try {
      data = await res.json();
    } catch {
      data = null;
    }
    if (!res.ok) {
      const detail = data && (data.detail || data.message);
      throw new Error(
        typeof detail === "string" ? detail : `Xato: ${res.status}`,
      );
    }
    return data;
  }

  function showMsg(text, isError = false) {
    staffMsg.hidden = false;
    staffMsg.textContent = text;
    staffMsg.classList.toggle("error", isError);
  }

  function escapeHtml(value) {
    return String(value ?? "")
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;")
      .replaceAll('"', "&quot;");
  }

  function statusBadge(status, label) {
    return `<span class="badge ${escapeHtml(status)}">${escapeHtml(label)}</span>`;
  }

  function toneClass(entry) {
    if (entry.isArchived) return "is-archived";
    if (entry.isGraded) return "is-graded";
    if (entry.isLate) return "is-late";
    if (entry.isReviewing) return "is-reviewing";
    if (entry.isSubmitted) return "is-submitted";
    if (entry.isInProgress) return "is-in-progress";
    if (entry.isAssigned) return "is-assigned";
    return "";
  }

  function renderEntries(entries, editable) {
    if (!entries.length) {
      return `<p class="entry-meta">Hali uy vazifasi yo‘q.</p>`;
    }
    const items = entries
      .map((e) => {
        const actions = editable
          ? `<div class="entry-actions">
              <select data-status-for="${escapeHtml(e.id)}" aria-label="Holat">
                <option value="berildi" ${e.status === "berildi" ? "selected" : ""}>Berildi</option>
                <option value="bajarilmoqda" ${e.status === "bajarilmoqda" ? "selected" : ""}>Bajarilmoqda</option>
                <option value="topshirildi" ${e.status === "topshirildi" ? "selected" : ""}>Topshirildi</option>
                <option value="tekshiruvda" ${e.status === "tekshiruvda" ? "selected" : ""}>Tekshiruvda</option>
                <option value="baholandi" ${e.status === "baholandi" ? "selected" : ""}>Baholandi</option>
                <option value="kechikdi" ${e.status === "kechikdi" ? "selected" : ""}>Kechikdi</option>
                <option value="arxiv" ${e.status === "arxiv" ? "selected" : ""}>Arxiv</option>
              </select>
              <button type="button" class="btn danger small" data-delete="${escapeHtml(e.id)}">O‘chirish</button>
            </div>`
          : "";
        return `<li class="entry ${toneClass(e)}">
          <div class="entry-top">
            <p class="entry-title">№ ${escapeHtml(e.number)} · ${escapeHtml(e.title)}</p>
            ${statusBadge(e.status, e.statusLabel)}
          </div>
          <p class="entry-meta">${escapeHtml(e.kindLabel)} · ${escapeHtml(e.levelLabel)}</p>
          <p class="entry-meta">${escapeHtml(e.dueDate)} · ${escapeHtml(e.scope)}${
            e.detail ? ` · ${escapeHtml(e.detail)}` : ""
          }</p>
          ${actions}
        </li>`;
      })
      .join("");
    return `<ul class="entry-list">${items}</ul>`;
  }

  function renderBoardBlock(data, editable) {
    const b = data.board || data;
    const chips = [
      `<span class="chip">Jami: ${data.entriesCount ?? 0}</span>`,
      data.assignedCount
        ? `<span class="chip">Berildi: ${data.assignedCount}</span>`
        : "",
      data.inProgressCount
        ? `<span class="chip">Bajarilmoqda: ${data.inProgressCount}</span>`
        : "",
      data.submittedCount
        ? `<span class="chip">Topshirildi: ${data.submittedCount}</span>`
        : "",
      data.reviewingCount
        ? `<span class="chip">Tekshiruv: ${data.reviewingCount}</span>`
        : "",
      data.gradedCount
        ? `<span class="chip">Baholandi: ${data.gradedCount}</span>`
        : "",
      data.lateCount
        ? `<span class="chip">Kechikdi: ${data.lateCount}</span>`
        : "",
      data.archivedCount
        ? `<span class="chip">Arxiv: ${data.archivedCount}</span>`
        : "",
    ]
      .filter(Boolean)
      .join("");

    return `<article class="office-card">
      <h3>${escapeHtml(b.name)}</h3>
      <div class="meta-row">
        <span>${escapeHtml(b.school)}</span>
        <span>Kod: <strong>${escapeHtml(b.code)}</strong></span>
        ${b.term ? `<span>${escapeHtml(b.term)}</span>` : ""}
        ${b.staffName ? `<span>O‘qituvchi: ${escapeHtml(b.staffName)}</span>` : ""}
      </div>
      <div class="counts">${chips}</div>
      ${renderEntries(data.entries || [], editable)}
    </article>`;
  }

  async function loadGuest(code) {
    guestResult.hidden = false;
    guestResult.innerHTML = `<p class="entry-meta">Yuklanmoqda…</p>`;
    try {
      const data = await api(`/api/public/board/${encodeURIComponent(code)}`);
      guestResult.innerHTML = renderBoardBlock(data, false);
    } catch (err) {
      guestResult.innerHTML = `<p class="msg error">${escapeHtml(err.message)}</p>`;
    }
  }

  function fillBoardSelect(boards) {
    entryBoard.innerHTML = boards
      .map(
        (b) =>
          `<option value="${escapeHtml(b.id)}">${escapeHtml(b.name)} (${escapeHtml(b.code)})</option>`,
      )
      .join("");
    entryForm.hidden = boards.length === 0;
  }

  function renderStaffBoards() {
    if (!meData || !meData.boards.length) {
      boardsList.innerHTML =
        `<p class="entry-meta">Avval daftar yarating.</p>`;
      fillBoardSelect([]);
      return;
    }
    fillBoardSelect(meData.boards);
    boardsList.innerHTML = meData.boards
      .map((b) =>
        renderBoardBlock(
          {
            board: b,
            entries: b.entries,
            entriesCount: b.entriesCount,
            assignedCount: b.assignedCount,
            inProgressCount: b.inProgressCount,
            submittedCount: b.submittedCount,
            reviewingCount: b.reviewingCount,
            gradedCount: b.gradedCount,
            lateCount: b.lateCount,
            archivedCount: b.archivedCount,
          },
          true,
        ),
      )
      .join("");

    boardsList.querySelectorAll("[data-status-for]").forEach((sel) => {
      sel.addEventListener("change", async () => {
        try {
          await api(`/api/entries/${sel.dataset.statusFor}/status`, {
            method: "PATCH",
            body: JSON.stringify({ status: sel.value }),
          });
          showMsg("Holat yangilandi");
          await refreshMe();
        } catch (err) {
          showMsg(err.message, true);
        }
      });
    });

    boardsList.querySelectorAll("[data-delete]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (!confirm("Uy vazifasini o‘chirishni xohlaysizmi?")) return;
        try {
          await api(`/api/entries/${btn.dataset.delete}`, { method: "DELETE" });
          showMsg("Vazifa o‘chirildi");
          await refreshMe();
        } catch (err) {
          showMsg(err.message, true);
        }
      });
    });
  }

  async function refreshMe() {
    meData = await api("/api/me");
    staffHello.textContent = `Salom, ${meData.staff.name}`;
    staffAuth.hidden = true;
    staffBoard.hidden = false;
    renderStaffBoards();
  }

  async function bootStaff() {
    if (!token()) {
      staffAuth.hidden = false;
      staffBoard.hidden = true;
      return;
    }
    try {
      await refreshMe();
    } catch {
      setToken("");
      staffAuth.hidden = false;
      staffBoard.hidden = true;
    }
  }

  document.querySelectorAll("[data-view]").forEach((el) => {
    el.addEventListener("click", () => {
      const name = el.dataset.view;
      showView(name);
      if (name === "staff") bootStaff();
    });
  });

  document.getElementById("brand-home").addEventListener("click", (e) => {
    e.preventDefault();
    showView("home");
  });

  useDemo.addEventListener("click", () => {
    boardCodeInput.value = (meta && meta.demoBoardCode) || "7AUYVZ";
    loadGuest(boardCodeInput.value);
  });

  guestForm.addEventListener("submit", (e) => {
    e.preventDefault();
    loadGuest(boardCodeInput.value.trim());
  });

  registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(registerForm);
    try {
      const data = await api("/api/staff/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      setToken(data.token);
      showMsg("Ro‘yxatdan o‘tdingiz");
      await refreshMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  boardForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(boardForm);
    try {
      await api("/api/boards", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          term: fd.get("term") || "",
        }),
      });
      boardForm.reset();
      showMsg("Daftar yaratildi");
      await refreshMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  entryForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(entryForm);
    try {
      await api("/api/entries", {
        method: "POST",
        body: JSON.stringify({
          boardId: fd.get("boardId"),
          number: fd.get("number"),
          title: fd.get("title"),
          kind: fd.get("kind"),
          level: fd.get("level"),
          dueDate: fd.get("dueDate"),
          status: fd.get("status"),
          scope: fd.get("scope"),
          detail: fd.get("detail") || "",
        }),
      });
      entryForm.reset();
      if (entryBoard.options.length) {
        entryBoard.selectedIndex = 0;
      }
      showMsg("Uy vazifa qo‘shildi");
      await refreshMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  logoutBtn.addEventListener("click", () => {
    setToken("");
    meData = null;
    staffAuth.hidden = false;
    staffBoard.hidden = true;
    staffMsg.hidden = true;
  });

  api("/api/meta")
    .then((data) => {
      meta = data;
    })
    .catch(() => {});
})();
