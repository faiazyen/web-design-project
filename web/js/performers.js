/* Performers list: filters the artists that are already in the HTML, by name and by type. */
(function () {
  "use strict";
  Site.ready(function () {
    var sel = document.getElementById("p-type"), name = document.getElementById("p-name"), form = document.getElementById("pf");
    var cards = Array.prototype.slice.call(document.querySelectorAll(".perf-item"));
    var groups = Array.prototype.slice.call(document.querySelectorAll(".perf-group"));
    var p = Site.params();
    if (p.type && sel.querySelector('option[value="' + p.type + '"]')) sel.value = p.type;
    if (p.name) name.value = p.name;

    /* Active filters: highlighted fields and removable chips for the type and the name. */
    var chipRow = document.getElementById("active-filters"), chipList = chipRow.querySelector("ul");
    function paintFilters(on) {
      sel.closest(".field").classList.toggle("is-active", !!sel.value);
      name.closest(".field").classList.toggle("is-active", !!name.value.trim());
      chipList.innerHTML = "";
      on.forEach(function (x) {
        var li = document.createElement("li"), b = document.createElement("button");
        b.type = "button"; b.className = "chip"; b.setAttribute("data-key", x.key);
        b.setAttribute("aria-label", "Remove filter " + x.text);
        b.innerHTML = Site.esc(x.text) + ' <span aria-hidden="true">\u2715</span>';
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
      if (k === "*" || k === "type") sel.value = "";
      if (k === "*" || k === "name") name.value = "";
      render();
      var next = chipList.querySelector("button");
      (next || (k === "name" ? name : (k === "type" ? sel : name))).focus();
    });

    function render() {
      var q = Site.norm(name.value.trim()), shown = 0;
      cards.forEach(function (c) {
        var m = (!sel.value || c.getAttribute("data-type") === sel.value) && (!q || c.getAttribute("data-name").indexOf(q) > -1);
        c.hidden = !m; if (m) shown++;
      });
      groups.forEach(function (g) { g.hidden = !g.querySelector(".perf-item:not([hidden])"); });
      var on = [];
      if (sel.value) on.push({ key: "type", text: "Type: " + sel.options[sel.selectedIndex].text });
      if (name.value.trim()) on.push({ key: "name", text: "Name: \u201c" + name.value.trim() + "\u201d" });
      paintFilters(on);
      var filtered = sel.value || q;
      document.getElementById("count").textContent = filtered ? "Showing " + shown + " of " + cards.length + " performers" : "Showing all " + cards.length + " performers";
      document.getElementById("none").hidden = shown !== 0;
    }
    form.addEventListener("input", render);
    form.addEventListener("change", render);
    form.addEventListener("submit", function (e) { e.preventDefault(); render(); });
    render();
  });
})();
