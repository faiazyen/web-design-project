/* My Programme: saved sessions per simulated account, clash warnings, calendar download (.ics). */
(function () {
  "use strict";
  Site.ready(function () {
    var out = document.getElementById("content");
    if (!Site.data) return;

    function ticketsHtml(u) {
      var orders = Site.sGet("atardecer.orders." + u.id, []);
      if (!orders.length) return '<h2>My tickets</h2><p>No tickets yet. <a href="tickets.html#checkout">Choose a pass</a> (a demonstration, nothing is charged).</p>';
      return "<h2>My tickets</h2>" + '<div class="grid grid-2">' + orders.slice().reverse().map(function (o) {
        return '<article class="card order-card"><h3>' + Site.esc(o.passName) + "</h3><p class=\"meta\">Order <span class=\"order-no\">" + Site.esc(o.id) + "</span> · " + o.qty + (o.qty === 1 ? " pass" : " passes") + " · €" + o.total + "</p>" +
          '<p><a class="btn btn-2 btn-small" href="tickets.html?order=' + encodeURIComponent(o.id) + '">View tickets</a></p></article>';
      }).join("") + "</div>";
    }

    function render() {
      var u = Site.currentUser();
      if (!u) {
        out.innerHTML = '<div class="empty"><p><strong>Log in to see your programme.</strong></p><p>My Programme is personal. Sign up takes a name and an email. It is a demo: nothing leaves your browser.</p>' +
          '<p class="btn-row"><a class="btn" href="login.html?next=my-programme.html">Log in / Sign up</a><a class="btn btn-2" href="programme.html">Browse the programme</a></p></div>';
        return;
      }
      var ids = Site.saved();
      var items = ids.map(function (id) { return Site.itemById[id]; }).filter(Boolean).sort(function (a, b) { return a.start < b.start ? -1 : 1; });
      var clash = Site.clashes(ids), nClash = Object.keys(clash).length;
      var html = "<p>Hi, <strong>" + Site.esc(u.name) + "</strong>. These sessions are saved in this browser.</p>";
      if (!items.length) { out.innerHTML = html + '<div class="empty"><p><strong>You have not saved any sessions yet.</strong></p><p><a class="btn" href="programme.html">Find sessions</a></p></div>' + ticketsHtml(u); return; }
      html += '<p class="count">' + items.length + (items.length === 1 ? " session saved" : " sessions saved") + "</p>";
      html += nClash ? '<p class="banner banner-warn" role="status">⚠ Clash: ' + nClash + " of your sessions overlap. Remove one of each pair.</p>" : '<p class="banner" role="status">✓ No clashes. All your sessions fit together.</p>';
      Site.data.days.forEach(function (d) {
        var day = items.filter(function (i) { return i.dayId === d.id; });
        if (!day.length) return;
        html += "<h2>" + Site.esc(Site.dateLong(d.id)) + '</h2><div class="session-list">' + day.map(function (it) {
          var warn = (clash[it.id] || []).map(function (o) { return '<p class="clash">⚠ Clash with “' + Site.esc(o.title) + "” (" + Site.esc(Site.range(o)) + ")</p>"; }).join("");
          return Site.sessionCard(it, { extra: warn, remove: true });
        }).join("") + "</div>";
      });
      html += '<p class="btn-row"><button type="button" class="btn" id="dl">Download calendar (.ics)</button><a class="btn btn-2" href="programme.html">Add more sessions</a></p>';
      html += ticketsHtml(u);
      out.innerHTML = html;
      Site.refreshSaveButtons();
      document.getElementById("dl").addEventListener("click", function () {
        Site.downloadIcs("my-programme-atardecer.ics", items.map(function (it) {
          var v = Site.venueById[it.venueId];
          return { id: it.id, title: it.title, start: it.start, end: it.end, location: v.name + ", " + v.address.streetAddress + ", " + v.address.addressLocality, description: it.description };
        }));
        Site.toast("Calendar file downloaded");
      });
    }

    document.addEventListener("programme-changed", render);   // the shared click handler already toggled the save
    render();
    document.documentElement.classList.add("ready");
  });
})();
