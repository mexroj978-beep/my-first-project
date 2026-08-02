(() => {
  const TOKEN_KEY = "avtobus_dispatcher_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    dispatcher: document.getElementById("view-dispatcher"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    routeCode: document.getElementById("route-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    dispatcherAuth: document.getElementById("dispatcher-auth"),
    dispatcherDesk: document.getElementById("dispatcher-desk"),
    dispatcherHello: document.getElementById("dispatcher-hello"),
    logout: document.getElementById("logout"),
    routeForm: document.getElementById("route-form"),
    stopForm: document.getElementById("stop-form"),
    stopRoute: document.getElementById("stop-route"),
    routesList: document.getElementById("routes-list"),
    dispatcherMsg: document.getElementById("dispatcher-msg"),
  };

  let metaDemo = "7AAVTO";
  let directionLabels = {
    borish: "Borish (uy → maktab)",
    qaytish: "Qaytish (maktab → uy)",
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

  function showDispatcherMsg(text, isError = false) {
    els.dispatcherMsg.hidden = false;
    els.dispatcherMsg.textContent = text;
    els.dispatcherMsg.classList.toggle("error", isError);
  }

  function renderStats(directionCounts, statusCounts) {
    const dirBits = Object.entries(directionCounts || {})
      .filter(([, n]) => n > 0)
      .map(([d, n]) => {
        const label = d === "borish" ? "Borish" : d === "qaytish" ? "Qaytish" : d;
        return `<span class="stat">${escapeHtml(label)}: ${n}</span>`;
      })
      .join("");
    const statusBits = `
      <span class="stat">Faol: ${statusCounts?.faol || 0}</span>
      <span class="stat">To‘xtatilgan: ${statusCounts?.toxtatilgan || 0}</span>
    `;
    return `<div class="stats">${statusBits}${dirBits}</div>`;
  }

  function renderStop(stop, withActions = false) {
    const statusClass = stop.isActive ? "busy" : "done";
    const actions = withActions
      ? `<div class="event-actions">
          <button type="button" class="btn ghost tiny" data-toggle="${escapeHtml(stop.id)}" data-status="${stop.status === "faol" ? "toxtatilgan" : "faol"}">
            ${stop.status === "faol" ? "To‘xtatish" : "Faollashtirish"}
          </button>
          <button type="button" class="btn ghost tiny" data-delete="${escapeHtml(stop.id)}">O‘chirish</button>
        </div>`
      : "";
    return `
      <article class="event">
        <div class="event-top">
          <h4 class="event-title">${escapeHtml(stop.title)}</h4>
          <span class="pill ${statusClass}">${escapeHtml(stop.statusLabel || stop.status)}</span>
        </div>
        <p class="event-meta">
          ${escapeHtml(stop.arriveTime)}
          · <span class="pill type">${escapeHtml(stop.directionLabel || directionLabels[stop.direction] || stop.direction)}</span>
          · #${escapeHtml(String(stop.order || 1))}
        </p>
        ${stop.note ? `<p class="event-note">${escapeHtml(stop.note)}</p>` : ""}
        ${actions}
      </article>
    `;
  }

  function renderParentView(data) {
    const stops = (data.stops || []).map((s) => renderStop(s)).join("") || "<p class=\"event-note\">Hali bekat yo‘q.</p>";
    const bus = data.route.busNumber ? ` · avtobus ${escapeHtml(data.route.busNumber)}` : "";
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <div class="board-head">
        <h3>${escapeHtml(data.route.name)}</h3>
        <p class="board-meta">${escapeHtml(data.route.school)} · ${escapeHtml(data.route.shiftLabel || data.route.shift)} · kod <span class="code-chip">${escapeHtml(data.route.code)}</span>${bus}${data.route.dispatcherName ? ` · ${escapeHtml(data.route.dispatcherName)}` : ""}</p>
      </div>
      ${renderStats(data.directionCounts, data.statusCounts)}
      <div class="event-list">${stops}</div>
    `;
  }

  function fillRouteSelect(routes) {
    els.stopRoute.innerHTML = routes
      .map((r) => `<option value="${escapeHtml(r.id)}">${escapeHtml(r.name)} (${escapeHtml(r.code)})</option>`)
      .join("");
    els.stopForm.querySelector("button[type=submit]").disabled = routes.length === 0;
  }

  function renderDesk(desk) {
    els.dispatcherHello.textContent = `Salom, ${desk.dispatcher.name}`;
    fillRouteSelect(desk.routes || []);
    if (desk.directionLabels) directionLabels = desk.directionLabels;

    els.routesList.innerHTML = (desk.routes || [])
      .map((route) => {
        const stops = (route.stops || []).map((s) => renderStop(s, true)).join("") || "<p class=\"event-note\">Hali bekat yo‘q.</p>";
        const bus = route.busNumber ? ` · avtobus ${escapeHtml(route.busNumber)}` : "";
        return `
          <section class="board-block">
            <h3>${escapeHtml(route.name)}</h3>
            <p class="board-meta">${escapeHtml(route.school)} · ${escapeHtml(route.shiftLabel || route.shift)} · kod <span class="code-chip">${escapeHtml(route.code)}</span>${bus} · ${route.stopsCount} bekat · ${route.activeCount} faol</p>
            ${renderStats(route.directionCounts, route.statusCounts)}
            <div class="event-list">${stops}</div>
          </section>
        `;
      })
      .join("") || "<p class=\"event-note\">Avval marshrut yarating.</p>";
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    els.dispatcherAuth.hidden = true;
    els.dispatcherDesk.hidden = false;
    renderDesk(desk);
  }

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoRouteCode || metaDemo;
      if (meta.directionLabels) directionLabels = meta.directionLabels;
      els.useDemo.textContent = metaDemo;
      els.routeCode.placeholder = metaDemo;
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
    els.routeCode.value = metaDemo;
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.routeCode.value.trim();
    try {
      const data = await api(`/api/public/route/${encodeURIComponent(code)}`);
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
      const data = await api("/api/dispatchers/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      await loadDesk();
      showDispatcherMsg("Ro‘yxatdan o‘tdingiz.");
    } catch (err) {
      showDispatcherMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    els.dispatcherDesk.hidden = true;
    els.dispatcherAuth.hidden = false;
    els.dispatcherMsg.hidden = true;
    els.registerForm.reset();
  });

  els.routeForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.routeForm);
    try {
      await api("/api/routes", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          busNumber: fd.get("busNumber") || "",
          shift: fd.get("shift"),
        }),
      });
      els.routeForm.reset();
      await loadDesk();
      showDispatcherMsg("Marshrut yaratildi.");
    } catch (err) {
      showDispatcherMsg(err.message, true);
    }
  });

  els.stopForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.stopForm);
    try {
      await api("/api/stops", {
        method: "POST",
        body: JSON.stringify({
          routeId: fd.get("routeId"),
          title: fd.get("title"),
          arriveTime: fd.get("arriveTime"),
          direction: fd.get("direction"),
          status: fd.get("status"),
          order: Number(fd.get("order") || 1),
          note: fd.get("note") || "",
        }),
      });
      const routeId = fd.get("routeId");
      els.stopForm.reset();
      if (routeId) els.stopRoute.value = routeId;
      els.stopForm.querySelector('[name="order"]').value = "1";
      await loadDesk();
      showDispatcherMsg("Bekat qo‘shildi.");
    } catch (err) {
      showDispatcherMsg(err.message, true);
    }
  });

  els.routesList.addEventListener("click", async (e) => {
    const toggleBtn = e.target.closest("[data-toggle]");
    const deleteBtn = e.target.closest("[data-delete]");
    try {
      if (toggleBtn) {
        await api(`/api/stops/${toggleBtn.dataset.toggle}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: toggleBtn.dataset.status }),
        });
        await loadDesk();
        showDispatcherMsg("Holat yangilandi.");
      } else if (deleteBtn) {
        await api(`/api/stops/${deleteBtn.dataset.delete}`, { method: "DELETE" });
        await loadDesk();
        showDispatcherMsg("Bekat o‘chirildi.");
      }
    } catch (err) {
      showDispatcherMsg(err.message, true);
    }
  });

  boot();
})();
