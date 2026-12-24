/* Venues page: interactive venue map. The venue details are already in the HTML. This only shows one panel at a time
   (the first venue is selected from the start, so the panel is never empty), moves between the pins with the arrow keys
   and lets the visitor pick a day for the session list. Without JavaScript all panels are listed one after another. */
(function () {
  "use strict";
  Site.ready(function () {
    var map = document.getElementById("venue-map");
    if (!map) return;
    map.hidden = false;
    var hint = document.getElementById("map-hint"); hint.hidden = false;
    var detail = document.getElementById("map-detail");
    var pins = Array.prototype.slice.call(map.querySelectorAll(".pin"));
    var panels = Array.prototype.slice.call(document.querySelectorAll(".map-panel"));
    if (detail) detail.removeAttribute("aria-live");   // the automatic first selection is not announced

    function showDay(panel, day) {
      Array.prototype.forEach.call(panel.querySelectorAll(".map-day"), function (d) { d.hidden = d.getAttribute("data-day") !== day; });
    }
    panels.forEach(function (p) {
      var pick = p.querySelector(".day-pick"), sel = p.querySelector("select");
      pick.hidden = false;
      showDay(p, sel.value);
      sel.addEventListener("change", function () { showDay(p, sel.value); });
    });

    function show(id) {
      var name = "";
      pins.forEach(function (b) {
        var on = b.getAttribute("data-venue") === id;
        b.setAttribute("aria-pressed", String(on));
        if (on) name = b.querySelector(".pin-name").textContent;
      });
      panels.forEach(function (p) { p.classList.toggle("active", p.getAttribute("data-venue") === id); });
      hint.textContent = "Showing " + name + ". Select another pin, or use the arrow keys and Enter, to change venue.";
    }
    pins.forEach(function (b, i) {
      b.addEventListener("click", function () { show(b.getAttribute("data-venue")); });
      b.addEventListener("keydown", function (e) {   // arrow keys move between the pins, Enter or Space selects
        var to = -1;
        if (e.key === "ArrowRight" || e.key === "ArrowDown") to = (i + 1) % pins.length;
        else if (e.key === "ArrowLeft" || e.key === "ArrowUp") to = (i - 1 + pins.length) % pins.length;
        else if (e.key === "Home") to = 0;
        else if (e.key === "End") to = pins.length - 1;
        if (to > -1) { e.preventDefault(); pins[to].focus(); }
      });
    });
    show(pins[0].getAttribute("data-venue"));
    if (detail) detail.setAttribute("aria-live", "polite");   // later changes are announced
  });
})();
