/* Tickets page: a simulated checkout. No payment, no card fields, nothing leaves the browser.
   Orders are kept in localStorage under atardecer.orders.<account id or "guest">. */
(function () {
  "use strict";
  Site.ready(function () {
    var form = document.getElementById("order-form");
    if (!form) return;
    var grid = document.getElementById("checkout-grid"), conf = document.getElementById("order-confirmation");
    var radios = Array.prototype.slice.call(form.querySelectorAll('input[name="pass"]'));
    var qty = document.getElementById("co-qty"), nameEl = document.getElementById("co-name"), emailEl = document.getElementById("co-email"), okEl = document.getElementById("co-ok");
    var summary = document.getElementById("os-body");
    var user = Site.currentUser();
    if (user) { nameEl.value = user.name; emailEl.value = user.email; }

    function chosen() { return radios.filter(function (r) { return r.checked; })[0]; }
    function money(n) { return "€" + n; }

    /* Whole numbers only. "1.5", "1e1", "-2", an empty field and text each get a message the visitor can read and fix. */
    function checkQty() {
      var raw = qty.value.trim(), r = chosen(), min = parseInt(r.getAttribute("data-min"), 10);
      if ((qty.validity && qty.validity.badInput) || raw === "") return { msg: "Please enter how many passes you want, as a whole number such as 2." };
      if (!/^\d+$/.test(raw)) return { msg: "Please enter a whole number of passes, for example 2. A part of a pass is not possible (you entered " + raw + ")." };
      var n = parseInt(raw, 10);
      if (n < min) return { msg: "The " + r.getAttribute("data-name") + " needs " + min + " or more." };
      if (n > 10) return { msg: "You can order up to 10 passes at a time." };
      return { n: n };
    }
    function showQtyError(final) {
      var c = checkQty();
      if (c.msg && !final && qty.value.trim() === "") c = {};   // do not scold an empty field while the visitor is still typing
      setErr("co-qty-err", c.msg || "", qty);
    }

    function paint() {
      var r = chosen(), c = checkQty();
      summary.innerHTML = "<dl class=\"facts grid2\"><dt>Pass</dt><dd>" + Site.esc(r.getAttribute("data-name")) + "</dd><dt>Price each</dt><dd>" + money(r.getAttribute("data-price")) + "</dd><dt>Passes</dt><dd>" +
        (c.n ? c.n : "–") + "</dd></dl><p class=\"os-total\"><span class=\"vh\">Total </span>" + (c.n ? money(parseInt(r.getAttribute("data-price"), 10) * c.n) : "–") + "</p>";
    }
    function choose(id) {
      radios.forEach(function (r) { r.checked = r.value === id; });
      var r = chosen(), min = parseInt(r.getAttribute("data-min"), 10);
      qty.min = String(min);
      if (!(parseInt(qty.value, 10) >= min)) qty.value = String(min);
      paint();
    }
    form.addEventListener("change", function (e) { if (e.target.name === "pass") { choose(e.target.value); showQtyError(false); } else paint(); });
    qty.addEventListener("input", function () { paint(); showQtyError(false); });
    qty.addEventListener("blur", function () { showQtyError(true); });

    // the Choose buttons on the pass cards and a ?pass= link from the home page
    Array.prototype.forEach.call(document.querySelectorAll("[data-choose]"), function (b) {
      b.hidden = false;
      b.addEventListener("click", function () {
        choose(b.getAttribute("data-choose"));
        document.getElementById("checkout").scrollIntoView();
        chosen().focus();
      });
    });
    var params = Site.params();
    if (params.ticket && radios.some(function (r) { return r.value === params.ticket; })) choose(params.ticket); else choose(radios[0].value);

    function setErr(id, msg, field) {
      var e = document.getElementById(id);
      e.hidden = !msg; e.textContent = msg || "";
      if (field) { if (msg) field.setAttribute("aria-invalid", "true"); else field.removeAttribute("aria-invalid"); }
    }
    function newId() {
      var A = "ABCDEFGHJKMNPQRSTUVWXYZ23456789", out = "";
      var buf = (window.crypto && crypto.getRandomValues) ? crypto.getRandomValues(new Uint8Array(6)) : null;
      for (var i = 0; i < 6; i++) out += A.charAt((buf ? buf[i] : Math.floor(Math.random() * 256)) % A.length);
      return "ATD27-" + out;
    }

    /* a drawn pattern that looks like a code but is not one: it is generated from the order number and cannot be scanned */
    function codeSvg(seed) {
      var n = 25, h = 2166136261, i, x, y;
      for (i = 0; i < seed.length; i++) { h ^= seed.charCodeAt(i); h = Math.imul(h, 16777619); }
      function rnd() { h += 0x6D2B79F5; var t = h; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }
      function inFinder(px, py) {
        var corners = [[0, 0], [n - 7, 0], [0, n - 7]];
        for (var k = 0; k < 3; k++) { var cx = corners[k][0], cy = corners[k][1]; if (px >= cx - 1 && px <= cx + 7 && py >= cy - 1 && py <= cy + 7) return { cx: cx, cy: cy }; }
        return null;
      }
      var d = "";
      for (y = 0; y < n; y++) for (x = 0; x < n; x++) {
        var f = inFinder(x, y), on;
        if (f) {
          var lx = x - f.cx, ly = y - f.cy;
          if (lx < 0 || ly < 0 || lx > 6 || ly > 6) on = false;
          else on = lx === 0 || ly === 0 || lx === 6 || ly === 6 || (lx >= 2 && lx <= 4 && ly >= 2 && ly <= 4);
        } else on = rnd() < 0.48;
        if (on) d += "M" + x + " " + y + "h1v1h-1z";
      }
      return '<svg viewBox="0 0 25 25" role="img" aria-label="Demo code, not scannable" shape-rendering="crispEdges"><path d="' + d + '"/></svg>';
    }

    function ticketHtml(o, i) {
      return '<article class="ticket" aria-label="Demo ticket ' + i + " of " + o.qty + '"><div class="ticket-main"><p class="eyebrow">Atardecer Bachata Festival</p><h3>' + Site.esc(o.passName) + "</h3>" +
        '<p class="ticket-holder">' + Site.esc(o.name) + '</p><p class="meta">25–27 June 2027 · Valencia, Spain</p><p class="ticket-demo">Demo ticket, not valid for entry</p></div>' +
        '<div class="ticket-side">' + codeSvg(o.id + "-" + i) + '<p class="order-no">' + o.id + "</p></div></article>";
    }

    function show(o, fresh) {
      var shown = Math.min(o.qty, 4), tickets = "";
      for (var i = 1; i <= shown; i++) tickets += ticketHtml(o, i);
      var when = new Date(o.ts).toLocaleString("en-GB", { dateStyle: "medium", timeStyle: "short" });
      var guest = Site.currentUser() ? "" : '<div class="banner guest-note" role="note"><p><strong>Guest order.</strong> This order is saved in this browser as a guest order. Log in or sign up to keep it in your profile.</p>' +
        '<p><a class="btn btn-small" href="login.html?claim=' + encodeURIComponent(o.id) + '&amp;next=my-programme.html">Log in or sign up to keep this order</a></p></div>';
      conf.innerHTML = '<h2 id="oc-h" tabindex="-1">' + (fresh ? "Order confirmed (demo)" : "Your demo order") + "</h2>" +
        '<p class="lede">Thank you, <strong>' + Site.esc(o.name) + "</strong>. Your order number is <strong class=\"order-no\">" + o.id + "</strong>. Nothing was charged and no email was sent.</p>" +
        '<dl class="facts grid2"><dt>Pass</dt><dd>' + Site.esc(o.passName) + "</dd><dt>Passes</dt><dd>" + o.qty + "</dd><dt>Total</dt><dd>" + money(o.total) + "</dd><dt>Email</dt><dd>" + Site.esc(o.email) + "</dd><dt>Ordered</dt><dd>" + Site.esc(when) + "</dd></dl>" +
        '<div id="tickets-print" class="tickets">' + tickets + (o.qty > shown ? '<p class="meta">And ' + (o.qty - shown) + " more demo ticket" + (o.qty - shown === 1 ? "" : "s") + " with the same order number.</p>" : "") + "</div>" + guest +
        '<p class="btn-row"><button class="btn" type="button" id="oc-print">Print tickets</button><button class="btn btn-2" type="button" id="oc-cal">' +
        '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-calendar"/></svg> Add festival days to calendar</button><a class="btn btn-2" href="my-programme.html">Open My Programme</a>' +
        '<button class="btn btn-2" type="button" id="oc-again">Order another pass</button></p>';
      grid.hidden = true; conf.hidden = false;
      document.getElementById("oc-print").addEventListener("click", function () { window.print(); });
      document.getElementById("oc-cal").addEventListener("click", function () {
        Site.downloadIcs("atardecer-festival-2027.ics", [{ id: "festival-" + o.id, title: "Atardecer Bachata Festival", allDay: true, start: "20270625", end: "20270628", location: "Valencia, Spain", description: "Demo order " + o.id }]);
        Site.toast("Calendar file downloaded");
      });
      document.getElementById("oc-again").addEventListener("click", function () {
        conf.hidden = true; grid.hidden = false; conf.innerHTML = "";
        if (window.history && history.replaceState) { try { history.replaceState(null, "", "tickets.html#checkout"); } catch (e) { /* ignore */ } }
        radios[0].focus();
      });
      document.getElementById("checkout").scrollIntoView();
      document.getElementById("oc-h").focus();
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var r = chosen(), cq = checkQty(), q = cq.n, bad = [];
      var qMsg = cq.msg || "";
      setErr("co-qty-err", qMsg, qty); if (qMsg) bad.push(qty);
      var nMsg = nameEl.value.trim() ? "" : "Please enter your name."; setErr("co-name-err", nMsg, nameEl); if (nMsg) bad.push(nameEl);
      var v = emailEl.value.trim(), eMsg = !v ? "Please enter your email." : (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v) ? "Please enter an email like name@example.com." : "");
      setErr("co-email-err", eMsg, emailEl); if (eMsg) bad.push(emailEl);
      var oMsg = okEl.checked ? "" : "Please tick the box to confirm you understand this is a demonstration."; setErr("co-ok-err", oMsg, okEl); if (oMsg) bad.push(okEl);
      if (bad.length) { bad[0].focus(); return; }
      var o = { id: newId(), passId: r.value, passName: r.getAttribute("data-name"), qty: q, total: parseInt(r.getAttribute("data-price"), 10) * q, name: nameEl.value.trim(), email: v, ts: new Date().toISOString() };
      var key = "atardecer.orders." + (Site.currentUser() ? Site.currentUser().id : "guest"), list = Site.sGet(key, []);
      list.push(o);
      if (!Site.sSet(key, list)) { setErr("co-ok-err", "This browser blocks storage, so the order cannot be kept. The demo needs storage to work.", okEl); okEl.focus(); return; }
      if (window.history && history.replaceState) { try { history.replaceState(null, "", "tickets.html?order=" + encodeURIComponent(o.id)); } catch (err) { /* ignore */ } }
      show(o, true);
    });

    // a saved order can be opened again with ?order=ID (the link in My Programme)
    if (params.order) {
      var keys = ["guest"]; if (user) keys.unshift(user.id);
      for (var k = 0; k < keys.length; k++) {
        var found = Site.sGet("atardecer.orders." + keys[k], []).filter(function (x) { return x.id === params.order; })[0];
        if (found) { show(found, false); break; }
      }
    }
  });
})();
