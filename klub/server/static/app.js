(() => {
  const TOKEN_KEY = "klub_coordinator_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    coordinator: document.getElementById("view-coordinator"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    catalogCode: document.getElementById("catalog-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    coordinatorAuth: document.getElementById("coordinator-auth"),
    coordinatorDesk: document.getElementById("coordinator-desk"),
    coordinatorHello: document.getElementById("coordinator-hello"),
    logout: document.getElementById("logout"),
    catalogForm: document.getElementById("catalog-form"),
    clubForm: document.getElementById("club-form"),
    clubCatalog: document.getElementById("club-catalog"),
    catalogsList: document.getElementById("catalogs-list"),
    coordinatorMsg: document.getElementById("coordinator-msg"),
  };

  let metaDemo = "7AKLUB";
  let categoryLabels = {
    sport: "Sport",
    fan: "Fan",
    sanat: "San’at",
    til: "Til",
    texnika: "Texnika",
  };
  let dayLabels = {
    dushanba: "Dushanba",
    seshanba: "Seshanba",
    chorshanba: "Chorshanba",
    payshanba: "Payshanba",
    juma: "Juma",
    shanba: "Shanba",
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

  function showCoordinatorMsg(text, isError = false) {
    els.coordinatorMsg.hidden = false;
    els.coordinatorMsg.textContent = text;
    els.coordinatorMsg.classList.toggle("error", isError);
  }

  function renderStats(categoryCounts, statusCounts) {
    const catBits = Object.entries(categoryCounts || {})
      .filter(([, n]) => n > 0)
      .map(([c, n]) => {
        const label = categoryLabels[c] || c;
        return `<span class="stat">${escapeHtml(label)}: ${n}</span>`;
      })
      .join("");
    const statusBits = `
      <span class="stat">Ochiq: ${statusCounts?.ochiq || 0}</span>
      <span class="stat">Yopiq: ${statusCounts?.yopiq || 0}</span>
    `;
    return `<div class="stats">${statusBits}${catBits}</div>`;
  }

  function renderClub(club, withActions = false) {
    const statusClass = club.isOpen ? "busy" : "done";
    const room = club.room ? ` · ${escapeHtml(club.room)}` : "";
    const teacher = club.teacher ? ` · ${escapeHtml(club.teacher)}` : "";
    const actions = withActions
      ? `<div class="event-actions">
          <button type="button" class="btn ghost tiny" data-toggle="${escapeHtml(club.id)}" data-status="${club.status === "ochiq" ? "yopiq" : "ochiq"}">
            ${club.status === "ochiq" ? "Yopish" : "Ochish"}
          </button>
          <button type="button" class="btn ghost tiny" data-delete="${escapeHtml(club.id)}">O‘chirish</button>
        </div>`
      : "";
    return `
      <article class="event">
        <div class="event-top">
          <h4 class="event-title">${escapeHtml(club.title)}</h4>
          <span class="pill ${statusClass}">${escapeHtml(club.statusLabel || club.status)}</span>
        </div>
        <p class="event-meta">
          ${escapeHtml(club.dayLabel || dayLabels[club.day] || club.day)}
          · ${escapeHtml(club.meetTime)}
          · <span class="pill type">${escapeHtml(club.categoryLabel || categoryLabels[club.category] || club.category)}</span>
          · ${escapeHtml(String(club.capacity || 0))} joy${room}${teacher}
        </p>
        ${club.note ? `<p class="event-note">${escapeHtml(club.note)}</p>` : ""}
        ${actions}
      </article>
    `;
  }

  function renderParentView(data) {
    const clubs = (data.clubs || []).map((c) => renderClub(c)).join("") || "<p class=\"event-note\">Hali to‘garak yo‘q.</p>";
    const season = data.catalog.season ? ` · ${escapeHtml(data.catalog.season)}` : "";
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <div class="board-head">
        <h3>${escapeHtml(data.catalog.name)}</h3>
        <p class="board-meta">${escapeHtml(data.catalog.school)}${season} · kod <span class="code-chip">${escapeHtml(data.catalog.code)}</span>${data.catalog.coordinatorName ? ` · ${escapeHtml(data.catalog.coordinatorName)}` : ""}</p>
      </div>
      ${renderStats(data.categoryCounts, data.statusCounts)}
      <div class="event-list">${clubs}</div>
    `;
  }

  function fillCatalogSelect(catalogs) {
    els.clubCatalog.innerHTML = catalogs
      .map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.name)} (${escapeHtml(c.code)})</option>`)
      .join("");
    els.clubForm.querySelector("button[type=submit]").disabled = catalogs.length === 0;
  }

  function renderDesk(desk) {
    els.coordinatorHello.textContent = `Salom, ${desk.coordinator.name}`;
    fillCatalogSelect(desk.catalogs || []);
    if (desk.categoryLabels) categoryLabels = desk.categoryLabels;
    if (desk.dayLabels) dayLabels = desk.dayLabels;

    els.catalogsList.innerHTML = (desk.catalogs || [])
      .map((catalog) => {
        const clubs = (catalog.clubs || []).map((c) => renderClub(c, true)).join("") || "<p class=\"event-note\">Hali to‘garak yo‘q.</p>";
        const season = catalog.season ? ` · ${escapeHtml(catalog.season)}` : "";
        return `
          <section class="board-block">
            <h3>${escapeHtml(catalog.name)}</h3>
            <p class="board-meta">${escapeHtml(catalog.school)}${season} · kod <span class="code-chip">${escapeHtml(catalog.code)}</span> · ${catalog.clubsCount} to‘garak · ${catalog.openCount} ochiq</p>
            ${renderStats(catalog.categoryCounts, catalog.statusCounts)}
            <div class="event-list">${clubs}</div>
          </section>
        `;
      })
      .join("") || "<p class=\"event-note\">Avval katalog yarating.</p>";
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    els.coordinatorAuth.hidden = true;
    els.coordinatorDesk.hidden = false;
    renderDesk(desk);
  }

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoCatalogCode || metaDemo;
      if (meta.categoryLabels) categoryLabels = meta.categoryLabels;
      if (meta.dayLabels) dayLabels = meta.dayLabels;
      els.useDemo.textContent = metaDemo;
      els.catalogCode.placeholder = metaDemo;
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
    els.catalogCode.value = metaDemo;
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.catalogCode.value.trim();
    try {
      const data = await api(`/api/public/catalog/${encodeURIComponent(code)}`);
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
      const data = await api("/api/coordinators/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      await loadDesk();
      showCoordinatorMsg("Ro‘yxatdan o‘tdingiz.");
    } catch (err) {
      showCoordinatorMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    els.coordinatorDesk.hidden = true;
    els.coordinatorAuth.hidden = false;
    els.coordinatorMsg.hidden = true;
    els.registerForm.reset();
  });

  els.catalogForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.catalogForm);
    try {
      await api("/api/catalogs", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          season: fd.get("season") || "",
        }),
      });
      els.catalogForm.reset();
      await loadDesk();
      showCoordinatorMsg("Katalog yaratildi.");
    } catch (err) {
      showCoordinatorMsg(err.message, true);
    }
  });

  els.clubForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.clubForm);
    try {
      await api("/api/clubs", {
        method: "POST",
        body: JSON.stringify({
          catalogId: fd.get("catalogId"),
          title: fd.get("title"),
          category: fd.get("category"),
          day: fd.get("day"),
          meetTime: fd.get("meetTime"),
          room: fd.get("room") || "",
          teacher: fd.get("teacher") || "",
          capacity: Number(fd.get("capacity") || 15),
          status: fd.get("status"),
          note: fd.get("note") || "",
        }),
      });
      const catalogId = fd.get("catalogId");
      els.clubForm.reset();
      if (catalogId) els.clubCatalog.value = catalogId;
      els.clubForm.querySelector('[name="capacity"]').value = "15";
      await loadDesk();
      showCoordinatorMsg("To‘garak qo‘shildi.");
    } catch (err) {
      showCoordinatorMsg(err.message, true);
    }
  });

  els.catalogsList.addEventListener("click", async (e) => {
    const toggleBtn = e.target.closest("[data-toggle]");
    const deleteBtn = e.target.closest("[data-delete]");
    try {
      if (toggleBtn) {
        await api(`/api/clubs/${toggleBtn.dataset.toggle}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: toggleBtn.dataset.status }),
        });
        await loadDesk();
        showCoordinatorMsg("Holat yangilandi.");
      } else if (deleteBtn) {
        await api(`/api/clubs/${deleteBtn.dataset.delete}`, { method: "DELETE" });
        await loadDesk();
        showCoordinatorMsg("To‘garak o‘chirildi.");
      }
    } catch (err) {
      showCoordinatorMsg(err.message, true);
    }
  });

  boot();
})();
