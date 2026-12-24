/* Programme page: filters (day, venue, type, level, role focus, day or night) for the list and the timetable,
   and the List / Timetable switch (the timetable scrolls sideways on a phone). Everything is already in the HTML: without JavaScript the full list is still there. */
(function () {
  "use strict";
  Site.ready(function () {
    var form = document.getElementById("filter-form");
    var ids = { day: "f-day", venue: "f-venue", type: "f-type", level: "f-level", role: "f-role", daypart: "f-daypart" };
    var cards = Array.prototype.slice.call(document.querySelectorAll(".session"));
    var groups = Array.prototype.slice.call(document.querySelectorAll(".day-group"));
    var cells = Array.prototype.slice.call(document.querySelectorAll(".tt-cell"));
    var ttDays = Array.prototype.slice.call(document.querySelectorAll(".tt-day"));
    var total = cards.length;
    var listView = document.getElementById("list-view"), ttView = document.getElementById("tt-view"), layout = document.getElementById("layout");
    var btnList = document.getElementById("view-list"), btnTt = document.getElementById("view-tt");
    var wide = window.matchMedia("(min-width: 900px)");
    var p = Site.params();
    var view = p.view === "timetable" ? "timetable" : "list";

    Object.keys(ids).forEach(function (k) {
      var el = document.getElementById(ids[k]);
      if (p[k] && el.querySelector('option[value="' + p[k] + '"]')) el.value = p[k];
    });

    function current() { var f = {}; Object.keys(ids).forEach(function (k) { f[k] = document.getElementById(ids[k]).value; }); return f; }
    function ok(c, f) {
      return (!f.day || c.getAttribute("data-day") === f.day) && (!f.venue || c.getAttribute("data-venue") === f.venue) && (!f.type || c.getAttribute("data-type") === f.type) &&
        (!f.level || c.getAttribute("data-level") === f.level) && (!f.daypart || c.getAttribute("data-daypart") === f.daypart) &&
        (!f.role || c.getAttribute("data-role") === f.role || (f.role !== "both" && c.getAttribute("data-role") === "both"));
    }

    /* Active filters: a highlighted field for every filter that is set, and a row of removable chips outside the folded panel. */
    var chipRow = document.getElementById("active-filters"), chipList = chipRow.querySelector("ul"), details = document.getElementById("filters");
    function paintFilters(f) {
      var keys = Object.keys(ids), on = keys.filter(function (k) { return f[k]; });
      keys.forEach(function (k) { document.getElementById(ids[k]).closest(".field").classList.toggle("is-active", !!f[k]); });
      details.classList.toggle("has-active", on.length > 0);
      chipList.innerHTML = "";
      on.forEach(function (k) {
        var el = document.getElementById(ids[k]), txt = document.querySelector('label[for="' + ids[k] + '"]').textContent.trim() + ": " + el.options[el.selectedIndex].text;
        var li = document.createElement("li"), b = document.createElement("button");
        b.type = "button"; b.className = "chip"; b.setAttribute("data-key", k);
        b.setAttribute("aria-label", "Remove filter " + txt);
        b.innerHTML = Site.esc(txt) + ' <span aria-hidden="true">\u2715</span>';
        li.appendChild(b); chipList.appendChild(li);
      });
      if (on.length) {
        var li2 = document.createElement("li"), c = document.createElement("button");
        c.type = "button"; c.className = "chip chip-clear"; c.setAttribute("data-key", "*"); c.setAttribute("aria-label", "Clear all filters"); c.textContent = "Clear all";
        li2.appendChild(c); chipList.appendChild(li2);
      }
      chipRow.hidden = on.length === 0;
    }
    chipList.addEventListener("click", function (e) {
      var b = e.target.closest ? e.target.closest("button[data-key]") : null;
      if (!b) return;
      var k = b.getAttribute("data-key");
      if (k === "*") Object.keys(ids).forEach(function (x) { document.getElementById(ids[x]).value = ""; }); else document.getElementById(ids[k]).value = "";
      render();
      var next = chipList.querySelector("button");
      (next || details.querySelector("summary")).focus();   // the panel may be folded on a phone, so focus the summary when no chip is left
    });

    function setView() {
      var tt = view === "timetable";
      listView.hidden = tt; ttView.hidden = !tt;
      btnList.setAttribute("aria-pressed", String(!tt)); btnTt.setAttribute("aria-pressed", String(tt));
      layout.classList.toggle("is-timetable", tt);
    }

    function render() {
      var f = current(), shown = 0;
      cards.forEach(function (c) { var m = ok(c, f); c.hidden = !m; if (m) shown++; });
      groups.forEach(function (g) {
        var n = g.querySelectorAll(".session:not([hidden])").length;
        g.hidden = n === 0;
        g.querySelector(".day-count").textContent = n;
      });
      cells.forEach(function (c) {
        var m = ok(c, f);
        c.classList.toggle("dim", !m);
        if (m) c.removeAttribute("inert"); else c.setAttribute("inert", "");
      });
      ttDays.forEach(function (d) { d.hidden = d.querySelectorAll(".tt-cell:not(.dim)").length === 0; });
      paintFilters(f);
      var active = Object.keys(f).filter(function (k) { return f[k]; }).length;
      document.getElementById("filter-badge").textContent = active ? "(" + active + " active)" : "";
      document.getElementById("count").textContent = active ? "Showing " + shown + " of " + total + " sessions" : "Showing all " + total + " sessions";
      document.getElementById("none").hidden = shown !== 0;
      try {
        var q = Object.keys(f).filter(function (k) { return f[k]; }).map(function (k) { return k + "=" + encodeURIComponent(f[k]); });
        if (view === "timetable") q.push("view=timetable");
        history.replaceState(null, "", "programme.html" + (q.length ? "?" + q.join("&") : ""));
      } catch (e) { /* file:// in some browsers */ }
    }

    form.addEventListener("change", render);
    form.addEventListener("submit", function (e) { e.preventDefault(); render(); });
    document.getElementById("clear").addEventListener("click", function () {
      Object.keys(ids).forEach(function (k) { document.getElementById(ids[k]).value = ""; });
      render();
      document.getElementById(ids.day).focus();
    });
    btnList.addEventListener("click", function () { view = "list"; setView(); render(); });
    btnTt.addEventListener("click", function () { view = "timetable"; setView(); render(); });
    if (wide.addEventListener) wide.addEventListener("change", function () { setView(); fit(); });

    // wide screens: filters always open. Phones: folded, so the first session is near the top (the badge shows how many filters are active).
    var panel = document.getElementById("filters");
    function fit() { if (wide.matches) panel.open = true; }
    fit();
    setView();
    render();
    if (!wide.matches) panel.open = false;
  });
})();
