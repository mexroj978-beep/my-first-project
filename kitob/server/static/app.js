(() => {
  const TOKEN_KEY = "kitob_librarian_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    librarian: document.getElementById("view-librarian"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    libraryCode: document.getElementById("library-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    librarianAuth: document.getElementById("librarian-auth"),
    librarianDesk: document.getElementById("librarian-desk"),
    librarianHello: document.getElementById("librarian-hello"),
    logout: document.getElementById("logout"),
    libraryForm: document.getElementById("library-form"),
    bookForm: document.getElementById("book-form"),
    bookLibrary: document.getElementById("book-library"),
    librariesList: document.getElementById("libraries-list"),
    librarianMsg: document.getElementById("librarian-msg"),
  };

  let metaDemo = "7AKITB";
  let deskCache = null;
  let genreLabels = {
    badiiy: "Badiiy",
    darslik: "Darslik",
    ilmiy: "Ilmiy",
    bolalar: "Bolalar",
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

  function showLibrarianMsg(text, isError = false) {
    els.librarianMsg.hidden = false;
    els.librarianMsg.textContent = text;
    els.librarianMsg.classList.toggle("error", isError);
  }

  function renderStats(genreCounts, statusCounts) {
    const genreBits = Object.entries(genreCounts || {})
      .filter(([, n]) => n > 0)
      .map(([g, n]) => `<span class="stat">${escapeHtml(genreLabels[g] || g)}: ${n}</span>`)
      .join("");
    const statusBits = `
      <span class="stat">Mavjud: ${statusCounts?.mavjud || 0}</span>
      <span class="stat">Band: ${statusCounts?.band || 0}</span>
    `;
    return `<div class="stats">${statusBits}${genreBits}</div>`;
  }

  function renderBook(book, withActions = false) {
    const statusClass = book.isAvailable ? "ok" : "busy";
    const actions = withActions
      ? `<div class="book-actions">
          <button type="button" class="btn ghost tiny" data-toggle="${escapeHtml(book.id)}" data-status="${book.isAvailable ? "band" : "mavjud"}">
            ${book.isAvailable ? "Band qilish" : "Qaytarildi"}
          </button>
          <button type="button" class="btn ghost tiny" data-delete="${escapeHtml(book.id)}">O‘chirish</button>
        </div>`
      : "";
    return `
      <article class="book">
        <div class="book-top">
          <h4 class="book-title">${escapeHtml(book.title)}</h4>
          <span class="pill ${statusClass}">${escapeHtml(book.statusLabel || book.status)}</span>
        </div>
        <p class="book-author">${escapeHtml(book.author)} · <span class="pill genre">${escapeHtml(book.genreLabel || book.genre)}</span></p>
        ${book.note ? `<p class="book-note">${escapeHtml(book.note)}</p>` : ""}
        ${actions}
      </article>
    `;
  }

  function renderParentView(data) {
    const books = (data.books || []).map((b) => renderBook(b)).join("") || "<p class=\"book-note\">Hali kitob yo‘q.</p>";
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <div class="lib-head">
        <h3>${escapeHtml(data.library.name)}</h3>
        <p class="lib-meta">${escapeHtml(data.library.school)} · kod <span class="code-chip">${escapeHtml(data.library.code)}</span>${data.library.librarianName ? ` · ${escapeHtml(data.library.librarianName)}` : ""}</p>
      </div>
      ${renderStats(data.genreCounts, data.statusCounts)}
      <div class="book-list">${books}</div>
    `;
  }

  function fillLibrarySelect(libraries) {
    els.bookLibrary.innerHTML = libraries
      .map((lib) => `<option value="${escapeHtml(lib.id)}">${escapeHtml(lib.name)} (${escapeHtml(lib.code)})</option>`)
      .join("");
    els.bookForm.querySelector("button[type=submit]").disabled = libraries.length === 0;
  }

  function renderDesk(desk) {
    deskCache = desk;
    els.librarianHello.textContent = `Salom, ${desk.librarian.name}`;
    fillLibrarySelect(desk.libraries || []);
    if (desk.genreLabels) genreLabels = desk.genreLabels;

    els.librariesList.innerHTML = (desk.libraries || [])
      .map((lib) => {
        const books = (lib.books || []).map((b) => renderBook(b, true)).join("") || "<p class=\"book-note\">Hali kitob yo‘q.</p>";
        return `
          <section class="library-block">
            <h3>${escapeHtml(lib.name)}</h3>
            <p class="lib-meta">${escapeHtml(lib.school)} · kod <span class="code-chip">${escapeHtml(lib.code)}</span> · ${lib.booksCount} kitob</p>
            ${renderStats(lib.genreCounts, lib.statusCounts)}
            <div class="book-list">${books}</div>
          </section>
        `;
      })
      .join("") || "<p class=\"book-note\">Avval kutubxona yarating.</p>";
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    els.librarianAuth.hidden = true;
    els.librarianDesk.hidden = false;
    renderDesk(desk);
  }

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoLibraryCode || metaDemo;
      if (meta.genreLabels) genreLabels = meta.genreLabels;
      els.useDemo.textContent = metaDemo;
      els.libraryCode.placeholder = metaDemo;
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
    els.libraryCode.value = metaDemo;
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.libraryCode.value.trim();
    try {
      const data = await api(`/api/public/library/${encodeURIComponent(code)}`);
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
      const data = await api("/api/librarians/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      await loadDesk();
      showLibrarianMsg("Ro‘yxatdan o‘tdingiz.");
    } catch (err) {
      showLibrarianMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    deskCache = null;
    els.librarianDesk.hidden = true;
    els.librarianAuth.hidden = false;
    els.librarianMsg.hidden = true;
    els.registerForm.reset();
  });

  els.libraryForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.libraryForm);
    try {
      await api("/api/libraries", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
        }),
      });
      els.libraryForm.reset();
      await loadDesk();
      showLibrarianMsg("Kutubxona yaratildi.");
    } catch (err) {
      showLibrarianMsg(err.message, true);
    }
  });

  els.bookForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.bookForm);
    try {
      await api("/api/books", {
        method: "POST",
        body: JSON.stringify({
          libraryId: fd.get("libraryId"),
          title: fd.get("title"),
          author: fd.get("author"),
          genre: fd.get("genre"),
          status: fd.get("status"),
          note: fd.get("note") || "",
        }),
      });
      const libraryId = fd.get("libraryId");
      els.bookForm.reset();
      if (libraryId) els.bookLibrary.value = libraryId;
      await loadDesk();
      showLibrarianMsg("Kitob qo‘shildi.");
    } catch (err) {
      showLibrarianMsg(err.message, true);
    }
  });

  els.librariesList.addEventListener("click", async (e) => {
    const toggleBtn = e.target.closest("[data-toggle]");
    const deleteBtn = e.target.closest("[data-delete]");
    try {
      if (toggleBtn) {
        await api(`/api/books/${toggleBtn.dataset.toggle}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: toggleBtn.dataset.status }),
        });
        await loadDesk();
        showLibrarianMsg("Holat yangilandi.");
      } else if (deleteBtn) {
        await api(`/api/books/${deleteBtn.dataset.delete}`, { method: "DELETE" });
        await loadDesk();
        showLibrarianMsg("Kitob o‘chirildi.");
      }
    } catch (err) {
      showLibrarianMsg(err.message, true);
    }
  });

  boot();
})();
