(() => {
  const TOKEN_KEY = "tadbir_organizer_token";

  const views = {
    home: document.getElementById("view-home"),
    parent: document.getElementById("view-parent"),
    organizer: document.getElementById("view-organizer"),
  };

  const els = {
    parentForm: document.getElementById("parent-form"),
    calendarCode: document.getElementById("calendar-code"),
    parentResult: document.getElementById("parent-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    organizerAuth: document.getElementById("organizer-auth"),
    organizerDesk: document.getElementById("organizer-desk"),
    organizerHello: document.getElementById("organizer-hello"),
    logout: document.getElementById("logout"),
    calendarForm: document.getElementById("calendar-form"),
    eventForm: document.getElementById("event-form"),
    eventCalendar: document.getElementById("event-calendar"),
    calendarsList: document.getElementById("calendars-list"),
    organizerMsg: document.getElementById("organizer-msg"),
  };

  let metaDemo = "7ATDBR";
  let typeLabels = {
    bayram: "Bayram",
    yigilis: "Yig‘ilish",
    sport: "Sport",
    konsert: "Konsert",
    ekskursiya: "Ekskursiya",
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

  function showOrganizerMsg(text, isError = false) {
    els.organizerMsg.hidden = false;
    els.organizerMsg.textContent = text;
    els.organizerMsg.classList.toggle("error", isError);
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

  function renderEvent(event, withActions = false) {
    const statusClass = event.isUpcoming ? "busy" : "done";
    const actions = withActions
      ? `<div class="event-actions">
          <button type="button" class="btn ghost tiny" data-toggle="${escapeHtml(event.id)}" data-status="${event.status === "rejalashtirilgan" ? "yakunlangan" : "rejalashtirilgan"}">
            ${event.status === "rejalashtirilgan" ? "Yakunlash" : "Qayta ochish"}
          </button>
          <button type="button" class="btn ghost tiny" data-delete="${escapeHtml(event.id)}">O‘chirish</button>
        </div>`
      : "";
    return `
      <article class="event">
        <div class="event-top">
          <h4 class="event-title">${escapeHtml(event.title)}</h4>
          <span class="pill ${statusClass}">${escapeHtml(event.statusLabel || event.status)}</span>
        </div>
        <p class="event-meta">
          ${escapeHtml(formatDate(event.eventDate))}
          · <span class="pill type">${escapeHtml(event.typeLabel || event.eventType)}</span>
          ${event.place ? ` · ${escapeHtml(event.place)}` : ""}
          ${event.audience ? ` · ${escapeHtml(event.audience)}` : ""}
        </p>
        ${event.note ? `<p class="event-note">${escapeHtml(event.note)}</p>` : ""}
        ${actions}
      </article>
    `;
  }

  function renderParentView(data) {
    const events = (data.events || []).map((e) => renderEvent(e)).join("") || "<p class=\"event-note\">Hali tadbir yo‘q.</p>";
    els.parentResult.hidden = false;
    els.parentResult.innerHTML = `
      <div class="board-head">
        <h3>${escapeHtml(data.calendar.name)}</h3>
        <p class="board-meta">${escapeHtml(data.calendar.school)} · kod <span class="code-chip">${escapeHtml(data.calendar.code)}</span>${data.calendar.organizerName ? ` · ${escapeHtml(data.calendar.organizerName)}` : ""}</p>
      </div>
      ${renderStats(data.typeCounts, data.statusCounts)}
      <div class="event-list">${events}</div>
    `;
  }

  function fillCalendarSelect(calendars) {
    els.eventCalendar.innerHTML = calendars
      .map((c) => `<option value="${escapeHtml(c.id)}">${escapeHtml(c.name)} (${escapeHtml(c.code)})</option>`)
      .join("");
    els.eventForm.querySelector("button[type=submit]").disabled = calendars.length === 0;
  }

  function renderDesk(desk) {
    els.organizerHello.textContent = `Salom, ${desk.organizer.name}`;
    fillCalendarSelect(desk.calendars || []);
    if (desk.typeLabels) typeLabels = desk.typeLabels;

    els.calendarsList.innerHTML = (desk.calendars || [])
      .map((calendar) => {
        const events = (calendar.events || []).map((e) => renderEvent(e, true)).join("") || "<p class=\"event-note\">Hali tadbir yo‘q.</p>";
        return `
          <section class="board-block">
            <h3>${escapeHtml(calendar.name)}</h3>
            <p class="board-meta">${escapeHtml(calendar.school)} · kod <span class="code-chip">${escapeHtml(calendar.code)}</span> · ${calendar.eventsCount} tadbir · ${calendar.upcomingCount} yaqin</p>
            ${renderStats(calendar.typeCounts, calendar.statusCounts)}
            <div class="event-list">${events}</div>
          </section>
        `;
      })
      .join("") || "<p class=\"event-note\">Avval tadbirlar taqvimini yarating.</p>";
  }

  async function loadDesk() {
    const desk = await api("/api/me");
    els.organizerAuth.hidden = true;
    els.organizerDesk.hidden = false;
    renderDesk(desk);
  }

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoCalendarCode || metaDemo;
      if (meta.typeLabels) typeLabels = meta.typeLabels;
      els.useDemo.textContent = metaDemo;
      els.calendarCode.placeholder = metaDemo;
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
    els.calendarCode.value = metaDemo;
  });

  els.parentForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.calendarCode.value.trim();
    try {
      const data = await api(`/api/public/calendar/${encodeURIComponent(code)}`);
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
      const data = await api("/api/organizers/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      await loadDesk();
      showOrganizerMsg("Ro‘yxatdan o‘tdingiz.");
    } catch (err) {
      showOrganizerMsg(err.message, true);
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    els.organizerDesk.hidden = true;
    els.organizerAuth.hidden = false;
    els.organizerMsg.hidden = true;
    els.registerForm.reset();
  });

  els.calendarForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.calendarForm);
    try {
      await api("/api/calendars", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
        }),
      });
      els.calendarForm.reset();
      await loadDesk();
      showOrganizerMsg("Tadbirlar taqvimi yaratildi.");
    } catch (err) {
      showOrganizerMsg(err.message, true);
    }
  });

  els.eventForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.eventForm);
    try {
      await api("/api/events", {
        method: "POST",
        body: JSON.stringify({
          calendarId: fd.get("calendarId"),
          title: fd.get("title"),
          eventDate: fd.get("eventDate"),
          eventType: fd.get("eventType"),
          status: fd.get("status"),
          place: fd.get("place") || "",
          audience: fd.get("audience") || "",
          note: fd.get("note") || "",
        }),
      });
      const calendarId = fd.get("calendarId");
      els.eventForm.reset();
      if (calendarId) els.eventCalendar.value = calendarId;
      await loadDesk();
      showOrganizerMsg("Tadbir qo‘shildi.");
    } catch (err) {
      showOrganizerMsg(err.message, true);
    }
  });

  els.calendarsList.addEventListener("click", async (e) => {
    const toggleBtn = e.target.closest("[data-toggle]");
    const deleteBtn = e.target.closest("[data-delete]");
    try {
      if (toggleBtn) {
        await api(`/api/events/${toggleBtn.dataset.toggle}/status`, {
          method: "PATCH",
          body: JSON.stringify({ status: toggleBtn.dataset.status }),
        });
        await loadDesk();
        showOrganizerMsg("Holat yangilandi.");
      } else if (deleteBtn) {
        await api(`/api/events/${deleteBtn.dataset.delete}`, { method: "DELETE" });
        await loadDesk();
        showOrganizerMsg("Tadbir o‘chirildi.");
      }
    } catch (err) {
      showOrganizerMsg(err.message, true);
    }
  });

  boot();
})();
