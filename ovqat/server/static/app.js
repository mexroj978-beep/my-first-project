(() => {
  const TOKEN_KEY = "ovqat_manager_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    manager: document.getElementById("view-manager"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    canteenCode: document.getElementById("canteen-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    managerAuth: document.getElementById("manager-auth"),
    managerDesk: document.getElementById("manager-desk"),
    managerHello: document.getElementById("manager-hello"),
    logout: document.getElementById("logout"),
    canteenForm: document.getElementById("canteen-form"),
    menuForm: document.getElementById("menu-form"),
    menuCanteen: document.getElementById("menu-canteen"),
    menuDay: document.getElementById("menu-day"),
    canteensList: document.getElementById("canteens-list"),
    managerMsg: document.getElementById("manager-msg"),
  };

  let metaDemo = "7AOVQT";
  let deskCache = null;
  let mealLabels = {
    nonushta: "Nonushta",
    tushlik: "Tushlik",
    poldnik: "Poldnik",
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

  function showManagerMsg(text, isError = false) {
    els.managerMsg.hidden = false;
    els.managerMsg.textContent = text;
    els.managerMsg.classList.toggle("error", isError);
  }

  function formatDay(iso) {
    try {
      return new Date(`${iso}T12:00:00`).toLocaleDateString("uz-UZ", {
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric",
      });
    } catch {
      return iso;
    }
  }

  function todayIso() {
    const d = new Date();
    const y = d.getFullYear();
    const m = String(d.getMonth() + 1).padStart(2, "0");
    const day = String(d.getDate()).padStart(2, "0");
    return `${y}-${m}-${day}`;
  }

  function renderStats(counts) {
    return `
      <div class="stats">
        <span class="stat nonushta">Nonushta: ${counts.nonushta || 0}</span>
        <span class="stat tushlik">Tushlik: ${counts.tushlik || 0}</span>
        <span class="stat poldnik">Poldnik: ${counts.poldnik || 0}</span>
      </div>
    `;
  }

  function renderMenus(menus, { manage = false } = {}) {
    if (!menus.length) {
      return `<p class="empty">Hali menyu yo‘q.</p>`;
    }
    return `<div class="menu-list">${menus
      .map((menu) => {
        const label = menu.mealLabel || mealLabels[menu.mealType] || menu.mealType;
        const actions = manage
          ? `<div class="menu-actions">
              <button type="button" class="btn danger small" data-del="${escapeHtml(menu.id)}">O‘chirish</button>
            </div>`
          : "";
        return `
          <article class="menu-item meal-${escapeHtml(menu.mealType)}">
            <div class="menu-top">
              <h4 class="menu-title">${escapeHtml(menu.title)}</h4>
              <div class="menu-meta">
                <span class="tag">${escapeHtml(label)}</span>
                ${menu.vegetarian ? `<span class="tag veg">Vegetarian</span>` : ""}
              </div>
            </div>
            <p class="menu-dishes">${escapeHtml(menu.dishes)}</p>
            ${menu.note ? `<div class="menu-meta">${escapeHtml(menu.note)}</div>` : ""}
            ${actions}
          </article>
        `;
      })
      .join("")}</div>`;
  }

  function renderDays(days, { manage = false } = {}) {
    if (!days.length) {
      return `<p class="empty">Hali menyu yo‘q.</p>`;
    }
    return days
      .map(
        (group) => `
      <section class="day-block ${group.isToday ? "today" : ""}">
        <div class="day-head">
          <h4 class="day-title">${escapeHtml(formatDay(group.day))}</h4>
          ${group.isToday ? `<span class="tag today">Bugun</span>` : ""}
        </div>
        ${renderMenus(group.menus || [], { manage })}
      </section>
    `,
      )
      .join("");
  }

  function renderParentCanteen(data) {
    const c = data.canteen;
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <article class="canteen-card">
        <header>
          <div>
            <h3>${escapeHtml(c.name)}</h3>
            <p class="canteen-meta">${escapeHtml(c.school)} · ${escapeHtml(c.managerName || "Oshxona")}</p>
          </div>
          <span class="code-pill">${escapeHtml(c.code)}</span>
        </header>
        ${renderStats(data.mealCounts || {})}
        <p class="canteen-meta">${data.menusCount} ta menyu · bugun: ${data.todayCount}</p>
        ${renderDays(data.days || [])}
      </article>
    `;
  }

  function fillCanteenSelect(canteens) {
    els.menuCanteen.innerHTML = canteens
      .map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.name)} (${escapeHtml(c.code)})</option>`)
      .join("");
    els.menuForm.hidden = canteens.length === 0;
  }

  function renderDesk(desk) {
    deskCache = desk;
    els.managerHello.textContent = `Salom, ${desk.manager.name}`;
    fillCanteenSelect(desk.canteens || []);
    if (desk.today) els.menuDay.value = desk.today;
    if (!desk.canteens.length) {
      els.canteensList.innerHTML = `<p class="empty">Avval oshxona yarating.</p>`;
      return;
    }
    els.canteensList.innerHTML = desk.canteens
      .map(
        (canteen) => `
      <article class="canteen-card" data-canteen="${escapeHtml(canteen.id)}">
        <header>
          <div>
            <h3>${escapeHtml(canteen.name)}</h3>
            <p class="canteen-meta">${escapeHtml(canteen.school)} · kod: <strong>${escapeHtml(canteen.code)}</strong></p>
          </div>
          <span class="code-pill">${escapeHtml(canteen.code)}</span>
        </header>
        ${renderStats(canteen.mealCounts || {})}
        ${renderDays(canteen.days || [], { manage: true })}
      </article>
    `,
      )
      .join("");
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    if (desk.mealLabels) mealLabels = desk.mealLabels;
    renderDesk(desk);
    els.managerAuth.hidden = true;
    els.managerDesk.hidden = false;
  }

  async function loadMeta() {
    try {
      const meta = await api("/api/meta");
      if (meta.demoCanteenCode) metaDemo = meta.demoCanteenCode;
      if (meta.mealLabels) mealLabels = meta.mealLabels;
      els.useDemo.textContent = metaDemo;
      els.canteenCode.placeholder = metaDemo;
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
    els.canteenCode.value = metaDemo;
    els.parentForm.requestSubmit();
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.canteenCode.value.trim();
    try {
      const data = await api(`/api/public/canteen/${encodeURIComponent(code)}`);
      renderParentCanteen(data);
    } catch (err) {
      els.parentResult.hidden = false;
      els.parentResult.innerHTML = `<p class="msg error">${escapeHtml(err.message)}</p>`;
    }
  });

  els.registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.registerForm);
    try {
      const data = await api("/api/managers/register", {
        method: "POST",
        body: JSON.stringify({
          name: String(fd.get("name") || ""),
          phone: String(fd.get("phone") || ""),
        }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      await loadDesk();
      showManagerMsg("Ro‘yxatdan o‘tdingiz.");
    } catch (err) {
      showManagerMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    deskCache = null;
    els.managerDesk.hidden = true;
    els.managerAuth.hidden = false;
    els.managerMsg.hidden = true;
    els.registerForm.reset();
  });

  els.canteenForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.canteenForm);
    try {
      await api("/api/canteens", {
        method: "POST",
        body: JSON.stringify({
          name: String(fd.get("name") || ""),
          school: String(fd.get("school") || ""),
        }),
      });
      els.canteenForm.reset();
      await loadDesk();
      showManagerMsg("Oshxona yaratildi. Kodni ota-onalarga ulashing.");
    } catch (err) {
      showManagerMsg(err.message, true);
    }
  });

  els.menuForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.menuForm);
    try {
      await api("/api/menus", {
        method: "POST",
        body: JSON.stringify({
          canteenId: String(fd.get("canteenId") || ""),
          day: String(fd.get("day") || ""),
          mealType: String(fd.get("mealType") || "tushlik"),
          title: String(fd.get("title") || ""),
          dishes: String(fd.get("dishes") || ""),
          note: String(fd.get("note") || ""),
          vegetarian: fd.get("vegetarian") === "on",
        }),
      });
      const keepCanteen = String(fd.get("canteenId") || "");
      const keepDay = String(fd.get("day") || todayIso());
      els.menuForm.reset();
      if (keepCanteen) els.menuCanteen.value = keepCanteen;
      els.menuDay.value = keepDay;
      await loadDesk();
      showManagerMsg("Menyu joylandi.");
    } catch (err) {
      showManagerMsg(err.message, true);
    }
  });

  els.canteensList.addEventListener("click", async (e) => {
    const delBtn = e.target.closest("[data-del]");
    if (!delBtn) return;
    try {
      if (!confirm("Menyuni o‘chirasizmi?")) return;
      await api(`/api/menus/${delBtn.dataset.del}`, { method: "DELETE" });
      await loadDesk();
      showManagerMsg("Menyu o‘chirildi.");
    } catch (err) {
      showManagerMsg(err.message, true);
    }
  });

  els.menuDay.value = todayIso();

  loadMeta().then(() => {
    if (localStorage.getItem(TOKEN_KEY)) {
      loadDesk().catch(() => localStorage.removeItem(TOKEN_KEY));
    }
  });
})();
