(() => {
  const TOKEN_KEY = "hujjat_token";

  const views = {
    home: document.getElementById("view-home"),
    guest: document.getElementById("view-guest"),
    staff: document.getElementById("view-staff"),
  };

  const guestForm = document.getElementById("guest-form");
  const guestResult = document.getElementById("guest-result");
  const officeCodeInput = document.getElementById("office-code");
  const useDemo = document.getElementById("use-demo");

  const registerForm = document.getElementById("register-form");
  const staffAuth = document.getElementById("staff-auth");
  const staffOffice = document.getElementById("staff-office");
  const staffHello = document.getElementById("staff-hello");
  const staffMsg = document.getElementById("staff-msg");
  const officeForm = document.getElementById("office-form");
  const entryForm = document.getElementById("entry-form");
  const entryOffice = document.getElementById("entry-office");
  const officesList = document.getElementById("offices-list");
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
    if (entry.isCancelled) return "is-cancelled";
    if (entry.isArchived) return "is-archived";
    if (entry.isSigned) return "is-signed";
    if (entry.isReviewed) return "is-reviewed";
    if (entry.isSent) return "is-sent";
    if (entry.isDraft) return "is-draft";
    return "";
  }

  function renderEntries(entries, editable) {
    if (!entries.length) {
      return `<p class="entry-meta">Hali hujjat yo‘q.</p>`;
    }
    const items = entries
      .map((e) => {
        const actions = editable
          ? `<div class="entry-actions">
              <select data-status-for="${escapeHtml(e.id)}" aria-label="Holat">
                <option value="qoralama" ${e.status === "qoralama" ? "selected" : ""}>Qoralama</option>
                <option value="yuborildi" ${e.status === "yuborildi" ? "selected" : ""}>Yuborildi</option>
                <option value="korildi" ${e.status === "korildi" ? "selected" : ""}>Ko‘rib chiqildi</option>
                <option value="imzolandi" ${e.status === "imzolandi" ? "selected" : ""}>Imzolandi</option>
                <option value="arxiv" ${e.status === "arxiv" ? "selected" : ""}>Arxiv</option>
                <option value="bekor" ${e.status === "bekor" ? "selected" : ""}>Bekor</option>
              </select>
              <button type="button" class="btn danger small" data-delete="${escapeHtml(e.id)}">O‘chirish</button>
            </div>`
          : "";
        const classBit = e.className
          ? ` · ${escapeHtml(e.className)}`
          : "";
        return `<li class="entry ${toneClass(e)}">
          <div class="entry-top">
            <p class="entry-title">${escapeHtml(e.title)}</p>
            ${statusBadge(e.status, e.statusLabel)}
          </div>
          <p class="entry-meta">${escapeHtml(e.kindLabel)} · ${escapeHtml(e.applicant)}${classBit}</p>
          <p class="entry-meta">${escapeHtml(e.requestDate)} · ${escapeHtml(e.requestTime)}${
            e.detail ? ` · ${escapeHtml(e.detail)}` : ""
          }</p>
          ${actions}
        </li>`;
      })
      .join("");
    return `<ul class="entry-list">${items}</ul>`;
  }

  function renderOfficeBlock(data, editable) {
    const o = data.office || data;
    const chips = [
      `<span class="chip">Jami: ${data.entriesCount ?? 0}</span>`,
      data.draftCount
        ? `<span class="chip">Qoralama: ${data.draftCount}</span>`
        : "",
      data.sentCount
        ? `<span class="chip">Yuborildi: ${data.sentCount}</span>`
        : "",
      data.reviewedCount
        ? `<span class="chip">Ko‘rildi: ${data.reviewedCount}</span>`
        : "",
      data.signedCount
        ? `<span class="chip">Imzolandi: ${data.signedCount}</span>`
        : "",
      data.archivedCount
        ? `<span class="chip">Arxiv: ${data.archivedCount}</span>`
        : "",
      data.cancelledCount
        ? `<span class="chip">Bekor: ${data.cancelledCount}</span>`
        : "",
    ]
      .filter(Boolean)
      .join("");

    return `<article class="office-card">
      <h3>${escapeHtml(o.name)}</h3>
      <div class="meta-row">
        <span>${escapeHtml(o.school)}</span>
        <span>Kod: <strong>${escapeHtml(o.code)}</strong></span>
        ${o.term ? `<span>${escapeHtml(o.term)}</span>` : ""}
        ${o.staffName ? `<span>Kotib: ${escapeHtml(o.staffName)}</span>` : ""}
      </div>
      <div class="counts">${chips}</div>
      ${renderEntries(data.entries || [], editable)}
    </article>`;
  }

  async function loadGuest(code) {
    guestResult.hidden = false;
    guestResult.innerHTML = `<p class="entry-meta">Yuklanmoqda…</p>`;
    try {
      const data = await api(`/api/public/office/${encodeURIComponent(code)}`);
      guestResult.innerHTML = renderOfficeBlock(data, false);
    } catch (err) {
      guestResult.innerHTML = `<p class="msg error">${escapeHtml(err.message)}</p>`;
    }
  }

  function fillOfficeSelect(offices) {
    entryOffice.innerHTML = offices
      .map(
        (o) =>
          `<option value="${escapeHtml(o.id)}">${escapeHtml(o.name)} (${escapeHtml(o.code)})</option>`,
      )
      .join("");
    entryForm.hidden = offices.length === 0;
  }

  function renderStaffBoards() {
    if (!meData || !meData.offices.length) {
      officesList.innerHTML =
        `<p class="entry-meta">Avval hujjat daftarini yarating.</p>`;
      fillOfficeSelect([]);
      return;
    }
    fillOfficeSelect(meData.offices);
    officesList.innerHTML = meData.offices
      .map((o) =>
        renderOfficeBlock(
          {
            office: o,
            entries: o.entries,
            entriesCount: o.entriesCount,
            draftCount: o.draftCount,
            sentCount: o.sentCount,
            reviewedCount: o.reviewedCount,
            signedCount: o.signedCount,
            archivedCount: o.archivedCount,
            cancelledCount: o.cancelledCount,
          },
          true,
        ),
      )
      .join("");

    officesList.querySelectorAll("[data-status-for]").forEach((sel) => {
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

    officesList.querySelectorAll("[data-delete]").forEach((btn) => {
      btn.addEventListener("click", async () => {
        if (!confirm("Hujjatni o‘chirishni xohlaysizmi?")) return;
        try {
          await api(`/api/entries/${btn.dataset.delete}`, { method: "DELETE" });
          showMsg("Hujjat o‘chirildi");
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
    staffOffice.hidden = false;
    renderStaffBoards();
  }

  async function bootStaff() {
    if (!token()) {
      staffAuth.hidden = false;
      staffOffice.hidden = true;
      return;
    }
    try {
      await refreshMe();
    } catch {
      setToken("");
      staffAuth.hidden = false;
      staffOffice.hidden = true;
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
    officeCodeInput.value = (meta && meta.demoOfficeCode) || "7AHUJT";
    loadGuest(officeCodeInput.value);
  });

  guestForm.addEventListener("submit", (e) => {
    e.preventDefault();
    loadGuest(officeCodeInput.value.trim());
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

  officeForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const fd = new FormData(officeForm);
    try {
      await api("/api/offices", {
        method: "POST",
        body: JSON.stringify({
          name: fd.get("name"),
          school: fd.get("school"),
          term: fd.get("term") || "",
        }),
      });
      officeForm.reset();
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
          officeId: fd.get("officeId"),
          title: fd.get("title"),
          kind: fd.get("kind"),
          applicant: fd.get("applicant"),
          requestDate: fd.get("requestDate"),
          requestTime: fd.get("requestTime"),
          className: fd.get("className") || "",
          status: fd.get("status"),
          detail: fd.get("detail") || "",
        }),
      });
      entryForm.reset();
      if (entryOffice.options.length) {
        entryOffice.selectedIndex = 0;
      }
      showMsg("Hujjat qo‘shildi");
      await refreshMe();
    } catch (err) {
      showMsg(err.message, true);
    }
  });

  logoutBtn.addEventListener("click", () => {
    setToken("");
    meData = null;
    staffAuth.hidden = false;
    staffOffice.hidden = true;
    staffMsg.hidden = true;
  });

  api("/api/meta")
    .then((data) => {
      meta = data;
    })
    .catch(() => {});
})();
