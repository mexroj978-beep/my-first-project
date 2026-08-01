const state = {
  token: localStorage.getItem("yagi_token") || "",
  user: null,
  meta: null,
  lastOtp: "",
  phone: "",
  step: "phone",
  matches: [],
  lastRequest: null,
};

async function api(path, options = {}) {
  const headers = { "Content-Type": "application/json", ...(options.headers || {}) };
  if (state.token) headers.Authorization = `Bearer ${state.token}`;
  const res = await fetch(path, { ...options, headers });
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.detail || "Xatolik yuz berdi");
  return data;
}

function formatPrice(n) {
  if (!n) return "Bepul";
  return `${n.toLocaleString("uz-UZ")} so‘m`;
}

function route() {
  return (location.hash.replace(/^#/, "") || "/").split("?")[0];
}

function $(sel, root = document) {
  return root.querySelector(sel);
}

function mountTemplate(id) {
  const app = $("#app");
  app.innerHTML = "";
  const tpl = document.getElementById(id);
  app.appendChild(tpl.content.cloneNode(true));
}

async function ensureMeta() {
  if (!state.meta) state.meta = await api("/api/meta");
}

async function refreshUser() {
  if (!state.token) {
    state.user = null;
    return;
  }
  try {
    const data = await api("/api/me");
    state.user = data.user;
  } catch {
    state.token = "";
    state.user = null;
    localStorage.removeItem("yagi_token");
  }
}

function updateNav() {
  const link = $("#nav-app");
  if (!link) return;
  link.textContent = state.user?.name ? "Kabinet" : "Kirish";
}

function renderHome() {
  mountTemplate("tpl-home");
}

function renderPricing() {
  mountTemplate("tpl-pricing");
  const grid = $("#plan-grid");
  grid.innerHTML = (state.meta?.plans || [])
    .map(
      (p) => `
      <article class="plan ${p.highlight ? "highlight" : ""}">
        <h3>${p.name}</h3>
        <div class="price">${formatPrice(p.priceUzs)} <span class="muted">/ ${p.period}</span></div>
        <p class="muted">${p.audience}</p>
        <ul>${p.features.map((f) => `<li>${f}</li>`).join("")}</ul>
      </article>`,
    )
    .join("");
}

function renderAppPanel() {
  mountTemplate("tpl-app");
  const panel = $("#app-panel");

  if (!state.token || !state.user) {
    if (state.step === "otp") {
      panel.innerHTML = `
        <div class="panel">
          <h2>SMS kod</h2>
          <p>${state.phone} raqamiga yuborilgan kodni kiriting.</p>
          ${state.lastOtp ? `<div class="demo-code">Demo OTP: ${state.lastOtp}</div>` : ""}
          <form id="otp-form">
            <div class="field"><label>Kod</label><input name="code" inputmode="numeric" maxlength="6" required /></div>
            <p class="error" hidden></p>
            <button class="btn teal block" type="submit">Tasdiqlash</button>
          </form>
        </div>`;
      $("#otp-form").onsubmit = async (e) => {
        e.preventDefault();
        const err = $(".error", panel);
        err.hidden = true;
        try {
          const code = new FormData(e.target).get("code");
          const data = await api("/api/auth/verify", {
            method: "POST",
            body: JSON.stringify({ phone: state.phone, code }),
          });
          state.token = data.token;
          state.user = data.user;
          localStorage.setItem("yagi_token", state.token);
          state.step = state.user.name ? "home" : "profile";
          updateNav();
          renderAppPanel();
        } catch (ex) {
          err.textContent = ex.message;
          err.hidden = false;
        }
      };
      return;
    }

    panel.innerHTML = `
      <div class="panel">
        <h2>Telefon orqali kirish</h2>
        <p>Demo rejimida OTP ekranda ko‘rsatiladi (keyin Eskiz/Playmobile).</p>
        <form id="phone-form">
          <div class="field"><label>Telefon</label><input name="phone" placeholder="90 123 45 67" required /></div>
          <p class="error" hidden></p>
          <button class="btn teal block" type="submit">Kod olish</button>
        </form>
      </div>`;
    $("#phone-form").onsubmit = async (e) => {
      e.preventDefault();
      const err = $(".error", panel);
      err.hidden = true;
      try {
        state.phone = String(new FormData(e.target).get("phone"));
        const data = await api("/api/auth/otp", {
          method: "POST",
          body: JSON.stringify({ phone: state.phone }),
        });
        state.lastOtp = data.demoCode || "";
        state.step = "otp";
        renderAppPanel();
      } catch (ex) {
        err.textContent = ex.message;
        err.hidden = false;
      }
    };
    return;
  }

  if (!state.user.name || state.step === "profile") {
    const cities = state.meta?.cities || [];
    const types = state.meta?.bloodTypes || [];
    panel.innerHTML = `
      <div class="panel">
        <h2>Profilni to‘ldiring</h2>
        <form id="profile-form">
          <div class="field"><label>Ism</label><input name="name" required /></div>
          <div class="field">
            <label>Rol</label>
            <select name="role">
              <option value="patient">Bemor / qarindosh</option>
              <option value="donor">Donor</option>
              <option value="hospital">Shifoxona</option>
            </select>
          </div>
          <div class="field">
            <label>Qon guruhi</label>
            <select name="bloodType">
              <option value="">—</option>
              ${types.map((t) => `<option value="${t}">${t}</option>`).join("")}
            </select>
          </div>
          <div class="field">
            <label>Shahar</label>
            <select name="city">
              ${cities.map((c) => `<option value="${c.name}" data-lat="${c.lat}" data-lng="${c.lng}">${c.name}</option>`).join("")}
            </select>
          </div>
          <p class="error" hidden></p>
          <button class="btn teal block" type="submit">Saqlash</button>
        </form>
      </div>`;
    $("#profile-form").onsubmit = async (e) => {
      e.preventDefault();
      const err = $(".error", panel);
      err.hidden = true;
      const fd = new FormData(e.target);
      const citySel = e.target.city;
      const opt = citySel.selectedOptions[0];
      try {
        const data = await api("/api/me/profile", {
          method: "POST",
          body: JSON.stringify({
            name: fd.get("name"),
            role: fd.get("role"),
            bloodType: fd.get("bloodType") || null,
            city: fd.get("city"),
            lat: Number(opt.dataset.lat),
            lng: Number(opt.dataset.lng),
          }),
        });
        state.user = data.user;
        state.step = "home";
        updateNav();
        renderAppPanel();
      } catch (ex) {
        err.textContent = ex.message;
        err.hidden = false;
      }
    };
    return;
  }

  const cities = state.meta?.cities || [];
  const types = state.meta?.bloodTypes || [];
  panel.innerHTML = `
    <div class="panel">
      <h2>Salom, ${state.user.name}</h2>
      <p class="muted">${state.user.role} · ${state.user.city}${state.user.bloodType ? " · " + state.user.bloodType : ""} · ${state.user.plan}</p>
      <h3 style="margin-top:1.25rem;font-family:var(--font-display)">Qon so‘rovi</h3>
      <form id="req-form">
        <div class="row">
          <div class="field">
            <label>Qon guruhi</label>
            <select name="bloodType">${types.map((t) => `<option value="${t}">${t}</option>`).join("")}</select>
          </div>
          <div class="field">
            <label>Birlik</label>
            <input name="units" type="number" min="1" max="20" value="1" />
          </div>
        </div>
        <div class="field"><label>Shifoxona</label><input name="hospitalName" value="Shahar shifoxonasi" required /></div>
        <div class="field">
          <label>Shahar</label>
          <select name="city">
            ${cities.map((c) => `<option value="${c.name}" data-lat="${c.lat}" data-lng="${c.lng}" ${c.name === state.user.city ? "selected" : ""}>${c.name}</option>`).join("")}
          </select>
        </div>
        <div class="field">
          <label>Shoshilinchlik</label>
          <select name="urgency">
            <option value="normal">Oddiy</option>
            <option value="urgent">Shoshilinch</option>
            <option value="critical">Kritik</option>
          </select>
        </div>
        <label class="field" style="flex-direction:row;align-items:center;gap:.5rem">
          <input type="checkbox" name="boosted" /> Tezlashtirish (50 km)
        </label>
        <div class="field"><label>Izoh</label><textarea name="note" rows="2" placeholder="Qisqa izoh"></textarea></div>
        <p class="error" hidden></p>
        <button class="btn teal block" type="submit">Mos donorlarni topish</button>
      </form>
      <div id="matches"></div>
      <button class="btn ghost block" id="logout" style="margin-top:1rem;color:var(--ink);outline-color:var(--line)">Chiqish</button>
    </div>`;

  $("#logout").onclick = () => {
    state.token = "";
    state.user = null;
    state.step = "phone";
    localStorage.removeItem("yagi_token");
    updateNav();
    renderAppPanel();
  };

  $("#req-form").onsubmit = async (e) => {
    e.preventDefault();
    const err = $(".error", panel);
    err.hidden = true;
    const fd = new FormData(e.target);
    const opt = e.target.city.selectedOptions[0];
    try {
      const data = await api("/api/requests", {
        method: "POST",
        body: JSON.stringify({
          bloodType: fd.get("bloodType"),
          units: Number(fd.get("units") || 1),
          hospitalName: fd.get("hospitalName"),
          city: fd.get("city"),
          lat: Number(opt.dataset.lat),
          lng: Number(opt.dataset.lng),
          urgency: fd.get("urgency"),
          boosted: Boolean(fd.get("boosted")),
          radiusKm: 15,
          note: fd.get("note") || "",
        }),
      });
      state.lastRequest = data.request;
      state.matches = data.matches || [];
      const box = $("#matches");
      if (!state.matches.length) {
        box.innerHTML = `<p class="muted" style="margin-top:1rem">Hozircha mos donor topilmadi. Radiusni oshiring yoki Tezlashtirishni yoqing.</p>`;
        return;
      }
      box.innerHTML = `
        <div class="match-list">
          ${state.matches
            .map(
              (m, i) => `
            <div class="match" style="animation-delay:${i * 60}ms">
              <div>
                <strong>${m.donor.name}</strong>
                <div class="meta">${m.donor.bloodType} · ${m.donor.city}${m.donor.plan === "donor_plus" ? " · Plus" : ""}</div>
              </div>
              <span class="badge">${m.distanceKm} km</span>
            </div>`,
            )
            .join("")}
        </div>`;
    } catch (ex) {
      err.textContent = ex.message;
      err.hidden = false;
    }
  };
}

async function render() {
  await ensureMeta();
  await refreshUser();
  updateNav();
  const r = route();
  if (r === "/pricing") renderPricing();
  else if (r === "/app") {
    state.step = state.user?.name ? "home" : state.token ? "profile" : "phone";
    renderAppPanel();
  } else renderHome();
}

document.addEventListener("click", (e) => {
  const a = e.target.closest("[data-link]");
  if (!a) return;
  e.preventDefault();
  const href = a.getAttribute("href");
  if (href && href.startsWith("#")) {
    location.hash = href.slice(1) || "/";
  }
});

window.addEventListener("hashchange", () => {
  render().catch(console.error);
});

render().catch(console.error);
