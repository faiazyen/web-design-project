/* Atardecer Bachata Festival: shared code for every page.
   The pages are complete HTML without this file. This code only adds: the phone menu, Day/Night switch, login status,
   Save buttons and the toast. Plain JavaScript, no build step, works from file://. */
(function () {
  "use strict";

  var root = document.documentElement.getAttribute("data-root") || "";
  var D = window.FESTIVAL_DATA || null;           // only loaded on Search and My Programme
  var Site = { root: root, data: D };
  window.Site = Site;

  /* ------------------------------------------------------------ helpers */
  Site.esc = function (s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; });
  };
  Site.norm = function (s) { return String(s == null ? "" : s).normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase(); };
  Site.params = function () {
    var out = {}, q = window.location.search.replace(/^\?/, "");
    if (!q) return out;
    q.split("&").forEach(function (pair) {
      var kv = pair.split("=");
      try { out[decodeURIComponent(kv[0])] = decodeURIComponent((kv[1] || "").replace(/\+/g, " ")); } catch (e) { /* ignore bad escapes */ }
    });
    return out;
  };
  Site.here = function () {   // path of this page relative to the site folder, for example sessions/x.html
    var parts = window.location.pathname.split("/"), depth = root.split("../").length - 1;
    return parts.slice(parts.length - 1 - depth).join("/") + window.location.search;
  };

  /* ------------------------------------------------------------ safe storage */
  function sGet(key, fallback) { try { var v = localStorage.getItem(key); return v === null ? fallback : JSON.parse(v); } catch (e) { return fallback; } }
  function sSet(key, val) { try { localStorage.setItem(key, JSON.stringify(val)); return true; } catch (e) { return false; } }
  var K_USERS = "atardecer.users", K_SESSION = "atardecer.session", K_PROG = "atardecer.programme.", K_PENDING = "atardecer.pending", K_THEME = "atardecer.theme", K_ORDERS = "atardecer.orders.", K_CLAIMED = "atardecer.claimed";
  Site.sGet = sGet; Site.sSet = sSet;
  Site.storageOk = (function () { try { localStorage.setItem("atardecer.test", "1"); localStorage.removeItem("atardecer.test"); return true; } catch (e) { return false; } })();

  /* ------------------------------------------------------------ simulated account (no backend, the password is never stored) */
  Site.currentUser = function () {
    var id = sGet(K_SESSION, null);
    if (!id) return null;
    var users = sGet(K_USERS, []);
    for (var i = 0; i < users.length; i++) if (users[i].id === id) return users[i];
    return null;
  };
  Site.signUp = function (name, email) {
    var users = sGet(K_USERS, []), e = email.trim().toLowerCase();
    for (var i = 0; i < users.length; i++) if (users[i].email === e) return { error: "An account with this email already exists in this browser. Please log in." };
    var user = { id: "u-" + Date.now().toString(36) + Math.floor(Math.random() * 1000).toString(36), name: name.trim(), email: e };
    users.push(user);
    if (!sSet(K_USERS, users)) return { error: "This browser blocks storage, so the demo account cannot be created." };
    sSet(K_SESSION, user.id);
    return { user: user };
  };
  Site.logIn = function (email) {
    var users = sGet(K_USERS, []), e = email.trim().toLowerCase();
    for (var i = 0; i < users.length; i++) if (users[i].email === e) { sSet(K_SESSION, users[i].id); return { user: users[i] }; }
    return { error: "No account in this browser. Please sign up first." };
  };
  Site.logOut = function () { try { localStorage.removeItem(K_SESSION); } catch (e) { /* ignore */ } };

  /* Guest orders (made while logged out) live under atardecer.orders.guest. They move into the profile of the account when
     opts.all is true (the visitor pressed the button), when the order email equals the account email, or when opts.claimId names the order
     (the link on the guest confirmation). Returns how many orders moved and leaves a note for the next page. */
  Site.guestOrders = function () { return sGet(K_ORDERS + "guest", []); };
  Site.claimGuestOrders = function (user, opts) {
    opts = opts || {};
    var guest = Site.guestOrders();
    if (!user || !guest.length) return 0;
    var mine = [], rest = [];
    guest.forEach(function (o) {
      var same = String(o.email || "").toLowerCase() === user.email;
      if (opts.all || same || (opts.claimId && o.id === opts.claimId)) mine.push(o); else rest.push(o);
    });
    if (!mine.length) return 0;
    var have = sGet(K_ORDERS + user.id, []), ids = have.map(function (o) { return o.id; });
    mine.forEach(function (o) { if (ids.indexOf(o.id) === -1) have.push(o); });
    if (!sSet(K_ORDERS + user.id, have)) return 0;
    sSet(K_ORDERS + "guest", rest);
    try { sessionStorage.setItem(K_CLAIMED, String(mine.length)); } catch (e) { /* ignore */ }
    return mine.length;
  };

  /* ------------------------------------------------------------ My Programme store */
  Site.saved = function () { var u = Site.currentUser(); return u ? sGet(K_PROG + u.id, []) : []; };
  Site.isSaved = function (id) { return Site.saved().indexOf(id) > -1; };
  function writeSaved(list) { var u = Site.currentUser(); if (u) sSet(K_PROG + u.id, list); }

  /* Toggle a session. Logged out: remember it, go to the simulated login, come back, finish the save. */
  Site.toggleSave = function (id, title) {
    if (!Site.currentUser()) {
      try { sessionStorage.setItem(K_PENDING, JSON.stringify({ id: id, title: title })); } catch (e) { /* ignore */ }
      window.location.href = root + "login.html?reason=save&next=" + encodeURIComponent(Site.here());
      return "login";
    }
    var list = Site.saved().slice(), idx = list.indexOf(id);
    if (idx > -1) { list.splice(idx, 1); writeSaved(list); return "removed"; }
    list.push(id); writeSaved(list); return "saved";
  };
  function finishPending() {
    if (!Site.currentUser()) return null;   // keep the pending save until the visitor is logged in
    var p = null;
    try { p = JSON.parse(sessionStorage.getItem(K_PENDING)); sessionStorage.removeItem(K_PENDING); } catch (e) { p = null; }
    if (p && p.id) {
      var list = Site.saved().slice();
      if (list.indexOf(p.id) === -1) { list.push(p.id); writeSaved(list); }
      return p;
    }
    return null;
  }

  /* ------------------------------------------------------------ Save buttons on static pages */
  function refreshSaveButtons() {
    var btns = document.querySelectorAll("[data-save]");
    for (var i = 0; i < btns.length; i++) {
      var b = btns[i], id = b.getAttribute("data-save"), title = b.getAttribute("data-title") || "";
      b.hidden = false;
      if (b.getAttribute("data-mode") === "remove") continue;
      var on = Site.isSaved(id);
      b.setAttribute("aria-pressed", String(on));
      b.setAttribute("aria-label", (on ? "Saved: " : "Save ") + title + (on ? ". Press to remove" : " to My Programme"));
      b.textContent = b.hasAttribute("data-compact") ? (on ? "✓" : "+") : (on ? "Saved ✓" : "Save");
    }
  }
  Site.refreshSaveButtons = refreshSaveButtons;

  var toastTimer = null;
  Site.toast = function (msg) {
    var t = document.getElementById("toast");
    if (!t) return;
    t.textContent = msg;
    t.className = "toast show";
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.className = "toast"; }, 3200);
  };

  /* ------------------------------------------------------------ clash check (one place; data.js on Search and My Programme, times.js elsewhere) */
  var T = window.SESSION_TIMES || null;           // id -> [start, end, title], generated by build-site.py
  function info(id) {
    if (D && Site.itemById && Site.itemById[id]) return Site.itemById[id];
    if (T && T[id]) return { id: id, start: T[id][0], end: T[id][1], title: T[id][2] };
    return null;
  }
  Site.range = function (it) { return it.start.slice(11, 16) + "–" + it.end.slice(11, 16); };
  Site.clashes = function (ids) {
    var list = ids.map(info).filter(Boolean), out = {};
    for (var i = 0; i < list.length; i++) for (var j = i + 1; j < list.length; j++) {
      var a = list[i], b = list[j];
      if (Date.parse(a.start) < Date.parse(b.end) && Date.parse(b.start) < Date.parse(a.end)) { (out[a.id] = out[a.id] || []).push(b); (out[b.id] = out[b.id] || []).push(a); }
    }
    return out;
  };
  /* Text for the toast and the card: 'Clash: this overlaps "Title" (12:30–13:45)' */
  Site.clashText = function (id, clash) {
    var list = clash[id] || [];
    return list.length ? "Clash: this overlaps " + list.map(function (o) { return "\u201c" + o.title + "\u201d (" + Site.range(o) + ")"; }).join(" and ") : "";
  };
  /* Show or clear a visible clash note under each saved session on this page (not on My Programme, which has its own notes). */
  Site.paintClashes = function () {
    var btns = document.querySelectorAll("[data-save]:not([data-mode='remove'])");
    var clash = Site.currentUser() ? Site.clashes(Site.saved()) : {};
    for (var i = 0; i < btns.length; i++) {
      var b = btns[i], id = b.getAttribute("data-save"), host = b.closest(".session") ? b.closest(".session").querySelector(".session-main") : (b.closest(".btn-row") || null);
      if (!host || b.closest(".tt-cell")) continue;
      var sel = "p.clash[data-clash-for='" + id + "']", sib = host.nextElementSibling;
      var note = host.classList.contains("btn-row") ? (sib && sib.matches(sel) ? sib : null) : host.querySelector(sel), txt = Site.isSaved(id) ? Site.clashText(id, clash) : "";
      if (!txt) { if (note) note.remove(); continue; }
      if (!note) {
        note = document.createElement("p"); note.className = "clash"; note.setAttribute("data-clash-for", id);
        if (host.classList.contains("btn-row")) host.parentNode.insertBefore(note, host.nextSibling); else host.appendChild(note);
      }
      note.textContent = "\u26a0 " + txt;
    }
  };

  /* ------------------------------------------------------------ shared data helpers (Search and My Programme only) */
  if (D) {
    var byId = function (list) { var m = {}; list.forEach(function (x) { m[x.id] = x; }); return m; };
    Site.items = D.programmeItems.slice().sort(function (a, b) { return a.start < b.start ? -1 : a.start > b.start ? 1 : 0; });
    Site.itemById = byId(D.programmeItems);
    Site.performerById = byId(D.performers);
    Site.venueById = byId(D.venues);
    Site.dayById = byId(D.days);
    Site.label = function (group, id) { var l = D.categories[group] || []; for (var i = 0; i < l.length; i++) if (l[i].id === id) return l[i].label; return id; };
    Site.country = function (code) { try { return new Intl.DisplayNames(["en"], { type: "region" }).of(code) || code; } catch (e) { return code; } };
    Site.sessionsOf = function (pid) { return Site.items.filter(function (i) { return i.performerIds.indexOf(pid) > -1; }); };
    var MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];
    Site.dateLong = function (dayId) { var d = Site.dayById[dayId], n = d.date.split("-"); return d.label + " " + parseInt(n[2], 10) + " " + MONTHS[parseInt(n[1], 10) - 1]; };
    Site.when = function (it) {
      var d = Site.dayById[it.dayId];
      return it.start.slice(0, 10) !== d.date ? d.label.slice(0, 3) + " night " + Site.range(it) + " (after midnight)" : d.label.slice(0, 3) + " " + Site.range(it);
    };
    Site.sessionCard = function (it, opts) {
      opts = opts || {};
      var v = Site.venueById[it.venueId];
      var people = it.performerIds.map(function (id) { return Site.performerById[id]; }).filter(Boolean).map(function (p) {
        return '<a href="performers/' + Site.esc(p.slug) + '.html">' + Site.esc(p.name) + "</a>";
      }).join(", ");
      var tags = [Site.label("types", it.type), Site.label("levels", it.level), Site.label("roleFocus", it.roleFocus)].map(function (t) { return '<li class="tag">' + Site.esc(t) + "</li>"; }).join("") +
        '<li class="tag tag-' + it.dayPart + '">' + (it.dayPart === "night" ? "Night" : "Day") + "</li>";
      var attrs = ' data-start="' + Site.esc(it.start) + '" data-end="' + Site.esc(it.end) + '" data-venue="' + Site.esc(it.venueId) + '"';
      var save = opts.remove
        ? '<button type="button" class="btn btn-2 btn-small" data-save="' + Site.esc(it.id) + '" data-mode="remove"' + attrs + ' data-title="' + Site.esc(it.title) + '" aria-label="Remove ' + Site.esc(it.title) + ' from My Programme">Remove</button>'
        : '<button type="button" class="btn btn-2 btn-small" data-save="' + Site.esc(it.id) + '" data-title="' + Site.esc(it.title) + '"' + attrs + ' hidden>Save</button>';
      var day = Site.dayById[it.dayId], late = it.start.slice(0, 10) !== day.date;
      var when = '<p class="when"><span class="day">' + Site.esc(day.label.slice(0, 3) + (late ? " night" : "")) + '</span> <time datetime="' + Site.esc(it.start) + '">' + it.start.slice(11, 16) + '</time>\u2013<time datetime="' + Site.esc(it.end) + '">' + it.end.slice(11, 16) + "</time>" + (late ? ' <span class="late">(after midnight)</span>' : "") + "</p>";
      return '<article class="session" data-id="' + Site.esc(it.id) + '"' + attrs + '>' + when + '<div class="session-main"><h3 class="session-title"><a href="sessions/' + Site.esc(it.slug) + '.html">' + Site.esc(it.title) + "</a></h3>" +
        '<ul class="tags" aria-label="Session details">' + tags + "</ul>" +
        '<p class="meta"><a href="venues/' + Site.esc(v.slug) + '.html">' + Site.esc(v.name) + "</a>" + (people ? " · With " + people : "") + "</p>" + (opts.extra || "") + '</div><div class="session-actions">' + save + "</div></article>";
    };
  }

  /* ------------------------------------------------------------ header: menu, theme, login status */
  function setupHeader() {
    var btn = document.querySelector(".menu-btn"), nav = document.getElementById("main-nav"), tools = document.getElementById("tools");
    if (btn && nav) {   // phones: search, login and the main menu fold behind one Menu button
      btn.hidden = false;
      var setOpen = function (open) { nav.classList.toggle("open", open); if (tools) tools.classList.toggle("open", open); btn.setAttribute("aria-expanded", String(open)); document.body.classList.toggle("menu-open", open); };
      btn.addEventListener("click", function () { setOpen(!nav.classList.contains("open")); });
      document.addEventListener("keydown", function (e) {
        if (e.key === "Escape" && nav.classList.contains("open")) { setOpen(false); btn.focus(); }
      });
    }

    var theme = document.getElementById("theme-btn"), html = document.documentElement;
    function paintTheme() {
      var night = html.getAttribute("data-theme") === "night";
      theme.textContent = night ? "Day" : "Night";
      theme.setAttribute("aria-label", night ? "Switch to day mode" : "Switch to night mode");
      var m = document.querySelector('meta[name="theme-color"]'); if (m) m.setAttribute("content", night ? "#0D1B2A" : "#FFF7EC");
    }
    if (theme) {
      theme.hidden = false; paintTheme();
      theme.addEventListener("click", function () {
        var next = html.getAttribute("data-theme") === "night" ? "day" : "night";
        html.setAttribute("data-theme", next);
        try { localStorage.setItem(K_THEME, next); } catch (e) { /* ignore */ }
        paintTheme();
      });
    }

    var auth = document.getElementById("auth"), u = Site.currentUser();
    if (auth) {
      if (u) {
        auth.innerHTML = "Hi, <strong>" + Site.esc(u.name) + '</strong> <button type="button" class="btn btn-2 btn-small" id="logout">Log out</button>';
        document.getElementById("logout").addEventListener("click", function () { Site.logOut(); window.location.href = root + "index.html"; });
      } else {
        auth.querySelector("a").href = root + "login.html?next=" + encodeURIComponent(Site.here());
      }
    }
  }


  /* ------------------------------------------------------------ calendar file (.ics), shared by My Programme and the session pages */
  function icsStamp(iso) { return new Date(iso).toISOString().replace(/[-:]/g, "").split(".")[0] + "Z"; }
  function icsText(s) { return String(s).replace(/\\/g, "\\\\").replace(/;/g, "\;").replace(/,/g, "\\,").replace(/\n/g, "\\n"); }
  Site.downloadIcs = function (filename, events) {
    var lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Atardecer Bachata Festival//Website//EN", "CALSCALE:GREGORIAN"], now = icsStamp(new Date().toISOString());
    events.forEach(function (e) {
      lines.push("BEGIN:VEVENT", "UID:" + e.id + "@atardecer.example", "DTSTAMP:" + now,
        e.allDay ? "DTSTART;VALUE=DATE:" + e.start : "DTSTART:" + icsStamp(e.start), e.allDay ? "DTEND;VALUE=DATE:" + e.end : "DTEND:" + icsStamp(e.end),
        "SUMMARY:" + icsText(e.title), "LOCATION:" + icsText(e.location || ""), "DESCRIPTION:" + icsText(e.description || ""), "END:VEVENT");
    });
    lines.push("END:VCALENDAR");
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([lines.join("\r\n")], { type: "text/calendar" }));
    a.download = filename;
    document.body.appendChild(a); a.click(); a.remove();
  };

  /* ------------------------------------------------------------ small features on static pages */
  function setupCountdown() {
    var el = document.querySelector("[data-countdown]");
    if (!el) return;
    var start = Date.parse(el.getAttribute("data-countdown")), end = start + 3 * 86400000, now = Date.now(), text;
    if (isNaN(start)) return;
    if (now < start) {
      var days = Math.ceil((start - now) / 86400000);
      text = days === 1 ? "Starts tomorrow" : days + " days to go";
    } else if (now < end) { text = "The festival is on now"; } else { return; }
    el.innerHTML = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-clock"/></svg> ' + Site.esc(text);
    el.hidden = false;
  }

  function setupSticky() {   // on the home page the Tickets button appears only after the hero, which has its own
    var cta = document.querySelector(".sticky-cta"), hero = document.querySelector(".hero");
    if (!cta || !hero || !("IntersectionObserver" in window)) return;
    cta.classList.add("is-hidden");
    new IntersectionObserver(function (es) { cta.classList.toggle("is-hidden", es[0].isIntersecting); }, { threshold: 0.3 }).observe(hero);
  }

  function setupNewsletter() {
    var form = document.getElementById("newsletter");
    if (!form) return;
    var input = document.getElementById("nl-email"), msg = document.getElementById("nl-msg");
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = input.value.trim();
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) {
        input.setAttribute("aria-invalid", "true");
        msg.textContent = v ? "Please enter an email like name@example.com." : "Please enter your email address.";
        input.focus();
        return;
      }
      input.removeAttribute("aria-invalid");
      var list = sGet("atardecer.newsletter", []);
      if (list.indexOf(v.toLowerCase()) === -1) list.push(v.toLowerCase());
      var ok = sSet("atardecer.newsletter", list);
      msg.textContent = ok ? "Thanks, you are on the list. This is a demonstration: the address stays in this browser." : "This browser blocks storage, so the address could not be kept.";
      if (ok) input.value = "";
    });
  }

  function setupSessionTools() {
    var ics = document.querySelectorAll("[data-ics-title]");
    for (var i = 0; i < ics.length; i++) {
      ics[i].hidden = false;
      ics[i].addEventListener("click", function () {
        var b = this;
        Site.downloadIcs("session-" + b.getAttribute("data-ics-id") + ".ics", [{ id: b.getAttribute("data-ics-id"), title: b.getAttribute("data-ics-title"), start: b.getAttribute("data-ics-start"),
          end: b.getAttribute("data-ics-end"), location: b.getAttribute("data-ics-location"), description: b.getAttribute("data-ics-text") }]);
        Site.toast("Calendar file downloaded");
      });
    }
    var sh = document.querySelectorAll("[data-share]");
    for (var j = 0; j < sh.length; j++) {
      sh[j].hidden = false;
      sh[j].addEventListener("click", function () { Site.share(this.getAttribute("data-share"), this); });
    }
  }

  /* ------------------------------------------------------------ share
     Pressing Share always opens a small panel with the address and a Copy link button, in every browser. Where the browser has a share
     menu it is opened too. Some browsers open nothing and report nothing, so the panel does not depend on that menu. */
  function legacyCopy(text) {
    var t = null, ok = false;
    try {
      t = document.createElement("textarea");
      t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.top = "0"; t.style.opacity = "0";
      document.body.appendChild(t); t.select(); t.setSelectionRange(0, text.length);
      ok = document.execCommand("copy");
    } catch (e) { ok = false; }
    if (t && t.parentNode) t.parentNode.removeChild(t);
    return ok;
  }
  function copyText(text) {   // resolves to true or false, never rejects
    if (navigator.clipboard && navigator.clipboard.writeText) {
      try { return navigator.clipboard.writeText(text).then(function () { return true; }, function () { return legacyCopy(text); }); } catch (e) { /* fall through */ }
    }
    return Promise.resolve(legacyCopy(text));
  }
  function shareBox(btn) {   // one panel per page, right under the button row
    var box = document.getElementById("share-box");
    if (box) return box;
    box = document.createElement("div");
    box.id = "share-box"; box.className = "share-box"; box.setAttribute("role", "group"); box.setAttribute("aria-label", "Share this page"); box.hidden = true;
    box.innerHTML = '<label for="share-url">Link to this page</label><div class="share-row"><input id="share-url" type="text" readonly>' +
      '<button type="button" class="btn btn-small" id="share-copy">Copy link</button><button type="button" class="btn btn-2 btn-small" id="share-app" hidden>Share with an app</button>' +
      '<button type="button" class="btn btn-2 btn-small" id="share-close">Close</button></div><p class="hint" id="share-status" role="status"></p>';
    var host = btn.closest(".btn-row") || btn.parentNode;
    host.parentNode.insertBefore(box, host.nextSibling);
    var input = box.querySelector("#share-url"), status = box.querySelector("#share-status");
    box.querySelector("#share-copy").addEventListener("click", function () {
      copyText(input.value).then(function (ok) {
        if (ok) { status.textContent = "Link copied. Paste it in a message."; Site.toast("Link copied"); return; }
        input.focus(); input.select();
        status.textContent = "Your browser did not allow copying. The address is selected: press Ctrl+C (on a Mac Cmd+C).";
      });
    });
    box.querySelector("#share-app").addEventListener("click", function () { openSheet(box.getAttribute("data-title"), input.value, status); });
    box.querySelector("#share-close").addEventListener("click", function () { box.hidden = true; btn.focus(); });
    return box;
  }
  function openSheet(title, url, status) {
    function failed(err) { if (err && err.name === "AbortError") return; status.textContent = "Your browser could not open its share menu. Use Copy link."; }
    try {
      var p = navigator.share({ title: title, text: title, url: url });
      if (p && p.then) p.then(function () { /* the menu did its job */ }, failed);
    } catch (e) { failed(e); }
  }
  Site.share = function (title, btn) {
    var canon = document.querySelector('link[rel="canonical"]'), url = canon && canon.href ? canon.href : window.location.href;   // the public address, also from a downloaded copy
    var box = shareBox(btn), sheet = !!navigator.share && /^https?:/i.test(url);
    box.setAttribute("data-title", title);
    box.querySelector("#share-url").value = url;
    box.querySelector("#share-app").hidden = !sheet;
    box.querySelector("#share-status").textContent = "Copy the link and paste it in a message.";
    box.hidden = false;
    box.querySelector("#share-copy").focus({ preventScroll: true });
    box.scrollIntoView({ block: "nearest" });   // scroll-margin keeps it clear of the floating Tickets button on phones
    if (sheet) openSheet(title, url, box.querySelector("#share-status"));
  };

  function addManifest() {   // the web app manifest is only fetched over http(s): a file:// page may not load it
    if (!/^https?:$/.test(window.location.protocol)) return;
    var l = document.createElement("link");
    l.rel = "manifest"; l.href = root + "manifest.webmanifest";
    document.head.appendChild(l);
  }

  function init() {
    addManifest();
    setupHeader();
    setupCountdown();
    setupSticky();
    setupNewsletter();
    setupSessionTools();
    refreshSaveButtons();
    if (!document.getElementById("content")) Site.paintClashes();
    document.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("[data-save]") : null;
      if (!b) return;
      var id = b.getAttribute("data-save"), title = b.getAttribute("data-title") || "this session";
      var res = Site.toggleSave(id, title);
      if (res === "login") return;
      refreshSaveButtons();
      var msg = res === "saved" ? "Saved to My Programme: " + title : "Removed from My Programme: " + title;
      if (res === "saved") { var ct = Site.clashText(id, Site.clashes(Site.saved())); if (ct) msg = "Saved. " + ct; }
      Site.toast(msg);
      if (!document.getElementById("content")) Site.paintClashes();   // not on My Programme
      document.dispatchEvent(new CustomEvent("programme-changed"));
    });
    var done = finishPending();
    if (done) {
      refreshSaveButtons(); if (!document.getElementById("content")) Site.paintClashes();
      var dc = Site.clashText(done.id, Site.clashes(Site.saved()));
      Site.toast(dc ? "Saved. " + dc : "Saved to My Programme: " + (done.title || "session"));
    }
    var claimed = 0;
    try { claimed = parseInt(sessionStorage.getItem(K_CLAIMED), 10) || 0; sessionStorage.removeItem(K_CLAIMED); } catch (e) { claimed = 0; }
    if (claimed) Site.toast(claimed + (claimed === 1 ? " order was" : " orders were") + " added to your profile");
    if (!Site.storageOk) {
      var w = document.createElement("p");
      w.className = "banner banner-warn wrap";
      w.textContent = "This browser blocks storage, so sign-up and saved sessions will not work in the demo.";
      document.body.insertBefore(w, document.getElementById("main"));
    }
  }
  Site.ready = function (fn) { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", fn); else fn(); };
  Site.ready(init);
})();
