// Icone dal set del Welcome Book
(function () {
  var I = window.RDH_ICONS || {};
  document.querySelectorAll("[data-ico]").forEach(function (el) {
    var n = el.getAttribute("data-ico");
    if (I[n]) el.innerHTML = I[n].replace("<svg ", '<svg aria-hidden="true" ') + "</svg>";
  });
  var b = document.querySelector(".burger"), nav = document.getElementById("nav");
  if (b && nav) b.addEventListener("click", function () { var o = nav.classList.toggle("open"); b.setAttribute("aria-expanded", o); });

  // Hero slider
  var hs = document.getElementById("heroSlides");
  if (hs) {
    var slides = [].slice.call(hs.querySelectorAll(".slide")), dots = document.getElementById("slDots"), idx = 0, timer;
    slides.forEach(function (_, i) { var d = document.createElement("button"); d.setAttribute("aria-label", "Foto " + (i + 1)); d.addEventListener("click", function () { go(i); }); dots.appendChild(d); });
    function go(i) {
      idx = (i + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle("on", k === idx); });
      [].forEach.call(dots.children, function (d, k) { d.classList.toggle("on", k === idx); });
      document.getElementById("slName").textContent = slides[idx].dataset.name;
      document.getElementById("slZone").textContent = slides[idx].dataset.zone;
      restart();
    }
    function restart() { clearInterval(timer); timer = setInterval(function () { go(idx + 1); }, 5500); }
    hs.querySelector(".sl-prev").addEventListener("click", function () { go(idx - 1); });
    hs.querySelector(".sl-next").addEventListener("click", function () { go(idx + 1); });
    go(0);
  }

  // Filtri zona
  var grid = document.getElementById("aptGrid");
  if (grid) {
    var btns = [].slice.call(document.querySelectorAll(".f"));
    function apply(z) {
      var n = 0;
      btns.forEach(function (x) { x.classList.toggle("on", x.dataset.filter === z); });
      [].forEach.call(grid.children, function (c) { var show = z === "tutti" || c.dataset.zone === z; c.hidden = !show; if (show) n++; });
      var em = document.getElementById("emptyMsg"); if (em) em.hidden = n > 0;
    }
    btns.forEach(function (x) { x.addEventListener("click", function () { apply(x.dataset.filter); history.replaceState(null, "", x.dataset.filter === "tutti" ? location.pathname : "?zona=" + x.dataset.filter); }); });
    var q = new URLSearchParams(location.search).get("zona");
    if (q && btns.some(function (x) { return x.dataset.filter === q; })) apply(q);
  }

  // Lightbox
  var lb = document.getElementById("lb"), P = window.RDH_PHOTOS || [];
  if (lb && P.length) {
    var cur = 0, img = lb.querySelector("img");
    function show(i) { cur = (i + P.length) % P.length; img.src = P[cur].src; img.alt = P[cur].alt; lb.classList.add("on"); }
    document.querySelectorAll("[data-lb]").forEach(function (el) { el.addEventListener("click", function () { show(+el.dataset.lb); }); });
    lb.querySelector(".x").addEventListener("click", function () { lb.classList.remove("on"); });
    lb.querySelector(".p").addEventListener("click", function () { show(cur - 1); });
    lb.querySelector(".n").addEventListener("click", function () { show(cur + 1); });
    lb.addEventListener("click", function (e) { if (e.target === lb) lb.classList.remove("on"); });
    document.addEventListener("keydown", function (e) { if (!lb.classList.contains("on")) return; if (e.key === "Escape") lb.classList.remove("on"); if (e.key === "ArrowLeft") show(cur - 1); if (e.key === "ArrowRight") show(cur + 1); });
  }
})();
