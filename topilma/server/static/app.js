(() => {
  const TOKEN_KEY = "topilma_staff_token";

  const views = {
    home: document.getElementById("view-home"),
    guest: document.getElementById("view-guest"),
    staff: document.getElementById("view-staff"),
  };

  const els = {
    guestForm: document.getElementById("guest-form"),
    deskCode: document.getElementById("desk-code"),
    guestResult: document.getElementById("guest-result"),
    useDemo: document.getElementById("use-demo"),
    registerForm: document.getElementById("register-form"),
    staffAuth: document.getElementById("staff-auth"),
    staffDesk: document.getElementById("staff-desk"),
    staffHello: document.getElementById("staff-hello"),
    logout: document.getElementById("logout"),
    deskForm: document.getElementById("desk-form"),
    itemForm: document.getElementById("item-form"),
    itemDesk: document.getElementById("item-desk"),
    desksList: document.getElementById("desks-list"),
    staffMsg: document.getElementById("staff-msg"),
  };

  let metaDemo = "7ATOPL";
  let kindLabels = {
    kiyim: "Kiyim",
    sumka: "Sumka",
    elektronika: "Elektronika",
    hujjat: "Hujjat",
    kalit: "Kalit",
    boshqa: "Boshqa",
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

  function showStaffMsg(text, isError = false) {
    els.staffMsg.hidden = false;
    els.staffMsg.textContent = text;
    els.staffMsg.classList.toggle("error", isError);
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
      <span class="stat">Saqlanmoqda: ${statusCounts?.saqlanmoqda || 0}</span>
      <span class="stat">Egasiga: ${statusCounts?.egasiga_berildi || 0}</span>
      <span class="stat">Yopiq: ${statusCounts?.yopiq || 0}</span>
    `;
    return `<div class="stats">${statusBits}${kindBits}</div>`;
  }

  function nextStatus(status) {
    if (status === "saqlanmoqda") return "egasiga_berildi";
    if (status === "egasiga_berildi") return "yopiq";
    return "saqlanmoqda";
  }

  function renderItem(item, withActions = false) {
    const badgeClass =
      item.status === "egasiga_berildi"
        ? "returned"
        : item.status === "yopiq"
          ? "closed"
          : "";
    const actions = withActions
      ? `<div class="actions">
          <button type="button" class="btn ghost tiny" data-status="${escapeHtml(item.id)}" data-next="${nextStatus(item.status)}">
            Holat: ${escapeHtml(item.statusLabel || item.status)}
          </button>
          <button type="button" class="btn ghost tiny" data-del="${escapeHtml(item.id)}">O‘chirish</button>
        </div>`
      : "";
    const place = item.place ? ` · ${escapeHtml(item.place)}` : "";
    const color = item.color ? ` · ${escapeHtml(item.color)}` : "";
    const contact = item.contact ? ` · ${escapeHtml(item.contact)}` : "";
    const note = item.note
      ? `<p class="meeting-meta">${escapeHtml(item.note)}</p>`
      : "";
    return `
      <article class="meeting">
        <div class="meeting-head">
          <p class="meeting-title">${escapeHtml(item.title)}</p>
          <span class="badge ${badgeClass}">${escapeHtml(item.statusLabel || item.status)}</span>
        </div>
        <p class="meeting-when">${escapeHtml(formatDate(item.foundDate))}${place}</p>
        <p class="meeting-meta">${escapeHtml(item.kindLabel || item.kind)}${color}${contact}</p>
        ${note}
        ${actions}
      </article>
    `;
  }

  function renderDesk(desk, withActions = false) {
    const items = (desk.items || []).map((i) => renderItem(i, withActions)).join("");
    const term = desk.term ? ` · ${escapeHtml(desk.term)}` : "";
    return `
      <article class="board-card">
        <h3>${escapeHtml(desk.name || desk.desk?.name || "")}</h3>
        <p class="meta">${escapeHtml(desk.school || "")}${term}</p>
        <span class="code-pill">${escapeHtml(desk.code || "")}</span>
        ${renderStats(desk.kindCounts, desk.statusCounts)}
        <div class="meeting-list">${items || "<p class='meta'>Hali buyum yo‘q.</p>"}</div>
      </article>
    `;
  }

  function renderGuestResult(data) {
    const desk = {
      ...data.desk,
      items: data.items,
      kindCounts: data.kindCounts,
      statusCounts: data.statusCounts,
    };
    els.guestResult.hidden = false;
    els.guestResult.innerHTML = renderDesk(desk, false);
  }

  function fillDeskSelect(desks) {
    els.itemDesk.innerHTML = desks
      .map(
        (d) =>
          `<option value="${escapeHtml(d.id)}">${escapeHtml(d.name)} (${escapeHtml(d.code)})</option>`
      )
      .join("");
  }

  async function loadStaffDesk() {
    const data = await api("/api/me");
    els.staffAuth.hidden = true;
    els.staffDesk.hidden = false;
    els.staffHello.textContent = `Salom, ${data.staff.name}`;
    fillDeskSelect(data.desks || []);
    els.desksList.innerHTML = (data.desks || [])
      .map((d) => renderDesk(d, true))
      .join("") || "<p class='meta'>Hali byuro yo‘q. Yuqoridan yarating.</p>";

    els.desksList.querySelectorAll("[data-status]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        try {
          await api(`/api/items/${btn.dataset.status}/status`, {
            method: "PATCH",
            body: JSON.stringify({ status: btn.dataset.next }),
          });
          showStaffMsg("Holat yangilandi");
          await loadStaffDesk();
        } catch (err) {
          showStaffMsg(err.message, true);
        }
      });
    });

    els.desksList.querySelectorAll("[data-del]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (!confirm("Buyumni o‘chirasizmi?")) return;
        try {
          await api(`/api/items/${btn.dataset.del}`, { method: "DELETE" });
          showStaffMsg("Buyum o‘chirildi");
          await loadStaffDesk();
        } catch (err) {
          showStaffMsg(err.message, true);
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
    els.deskCode.value = metaDemo;
    els.guestForm.requestSubmit();
  });

  els.guestForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const code = els.deskCode.value.trim();
    try {
      const data = await api(`/api/public/desk/${encodeURIComponent(code)}`);
      renderGuestResult(data);
    } catch (err) {
      els.guestResult.hidden = false;
      els.guestResult.innerHTML = `<p class="msg error">${escapeHtml(err.message)}</p>`;
    }
  });

  els.registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.registerForm);
    try {
      const data = await api("/api/staff/register", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          phone: fd.get("phone"),
        }),
      });
      localStorage.setItem(TOKEN_KEY, data.token);
      showStaffMsg("Ro‘yxatdan o‘tildi");
      await loadStaffDesk();
    } catch (err) {
      showStaffMsg(err.message, true);
      els.staffMsg.hidden = false;
    }
  });

  els.logout.addEventListener("click", () => {
    localStorage.removeItem(TOKEN_KEY);
    els.staffDesk.hidden = true;
    els.staffAuth.hidden = false;
    els.desksList.innerHTML = "";
    els.staffMsg.hidden = true;
  });

  els.deskForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.deskForm);
    try {
      await api("/api/desks", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          term: fd.get("term") || "",
        }),
      });
      els.deskForm.reset();
      showStaffMsg("Byuro yaratildi");
      await loadStaffDesk();
    } catch (err) {
      showStaffMsg(err.message, true);
    }
  });

  els.itemForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(els.itemForm);
    try {
      await api("/api/items", {
        method: "POST",
        body: JSON.stringify({
          deskId: fd.get("deskId"),
          title: fd.get("title"),
          kind: fd.get("kind"),
          foundDate: fd.get("foundDate"),
          place: fd.get("place") || "",
          color: fd.get("color") || "",
          status: fd.get("status"),
          note: fd.get("note") || "",
          contact: fd.get("contact") || "",
        }),
      });
      const deskId = fd.get("deskId");
      els.itemForm.reset();
      if (deskId) els.itemDesk.value = deskId;
      showStaffMsg("Buyum qo‘shildi");
      await loadStaffDesk();
    } catch (err) {
      showStaffMsg(err.message, true);
    }
  });

  async function boot() {
    try {
      const meta = await api("/api/meta");
      metaDemo = meta.demoDeskCode || "7ATOPL";
      kindLabels = meta.kindLabels || kindLabels;
      els.deskCode.placeholder = metaDemo;
      els.useDemo.textContent = metaDemo;
    } catch {
      /* ignore */
    }
    if (localStorage.getItem(TOKEN_KEY)) {
      try {
        await loadStaffDesk();
      } catch {
        localStorage.removeItem(TOKEN_KEY);
      }
    }
  }

  boot();
})();
