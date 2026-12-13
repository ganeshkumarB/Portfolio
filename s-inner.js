/* Concept S, inner pages: theme toggle (shared "theme" key and pm:theme event, as on the home page and the live site),
   Lenis smooth scroll, and pieces that settle into place as they come into view. Reduced motion: no smoothing, no settle. */
(function () {
  "use strict";
  var root = document.documentElement;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches || root.classList.contains("reduce-motion");   /* device setting or the preferences panel */

  /* theme */
  var tb = $("#themeBtn");
  function label() { if (tb) tb.setAttribute("aria-label", root.dataset.theme === "dark" ? "Switch to light theme" : "Switch to dark theme"); }
  label(); document.addEventListener("pm:theme", label);
  var rm0 = root.classList.contains("reduce-motion");
  addEventListener("prefs:change", function () { if (root.classList.contains("reduce-motion") !== rm0) location.reload(); });
  if (tb) tb.addEventListener("click", function () {
    var dark = root.dataset.theme !== "dark";
    if (dark) root.dataset.theme = "dark"; else root.removeAttribute("data-theme");
    try { localStorage.setItem("theme", dark ? "dark" : "light"); } catch (e) {}
    label(); document.dispatchEvent(new CustomEvent("pm:theme"));
  });

  /* the home page's sections sit behind the menu button */
  (function () {
    var nav = $(".nav"), mb = $("#navMenu"); if (!nav || !mb) return;
    function setOpen(o) { nav.classList.toggle("is-open", o); mb.setAttribute("aria-expanded", o ? "true" : "false"); }
    mb.addEventListener("click", function () { setOpen(!nav.classList.contains("is-open")); });
    document.addEventListener("click", function (e) { if (!nav.contains(e.target)) setOpen(false); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && nav.classList.contains("is-open")) { setOpen(false); mb.focus(); } });
  })();

  /* smooth scroll, kept off Sunny's chat and any scrolling panel */
  if (!reduce && window.Lenis) {
    var lenis = new Lenis({ lerp: 0.12, prevent: function (n) { return !!(n.closest && n.closest(".prefs, .ask, .sunny, dialog, [data-lenis-prevent]")); } });
    window.pmLenis = lenis;   /* the footer's Back to top uses it */
    /* keyboard: Lenis swallows the browser's own focus scroll, so bring a Tab stop into view ourselves */
    document.addEventListener("focusin", function (e) { var t = e.target; if (!t || !t.getBoundingClientRect || t.closest(".nav, .prefs, dialog, .sunny, .ask")) return; var r = t.getBoundingClientRect(); if (r.bottom > innerHeight - 24 || r.top < 88) lenis.scrollTo(t, { offset: -Math.round(innerHeight / 3), duration: .6 }); });
    window.lenis = lenis;
    (function raf(t) { lenis.raf(t); requestAnimationFrame(raf); })(0);
    $$('a[href^="#"]').forEach(function (a) {
      a.addEventListener("click", function (e) { var id = a.getAttribute("href"); if (id.length < 2) return; var t = document.getElementById(id.slice(1)); if (!t) return; e.preventDefault(); lenis.scrollTo(t, { offset: -88 }); history.replaceState(null, "", id); });
    });
  }

  /* minimal illustrations: the full recreated screen is one click away */
  $$(".mv__t").forEach(function (b) {
    var mv = b.closest(".mv"), full = document.getElementById(b.getAttribute("aria-controls")), lbl = $(".mv__tl", b), show = lbl.textContent;
    b.addEventListener("click", function () {
      var open = b.getAttribute("aria-expanded") !== "true";
      b.setAttribute("aria-expanded", String(open));
      full.hidden = !open; mv.classList.toggle("open", open);
      lbl.textContent = open ? "Show the illustration" : show;
      if (!open) { center(); assemble(); }
    });
  });

  /* design-system demo: Light/Dark and Desktop/Tablet/Mobile switch the demo's own data-theme / data-platform,
     which the system's CSS (ds-system.css) already responds to */
  $$(".dsy-seg[data-dsx-for]").forEach(function (seg) {
    var target = document.getElementById(seg.getAttribute("data-dsx-for")), kind = seg.getAttribute("data-kind");
    if (!target || !kind) return;
    seg.addEventListener("click", function (e) {
      var b = e.target.closest("button[data-v]"); if (!b) return;
      $$("button[data-v]", seg).forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      target.setAttribute("data-" + kind, b.getAttribute("data-v"));
    });
  });

  /* the pieces are placed in % but sized in em, so their group is re-centred on the plate at every width
     (wires move with it; on phones the pieces stack and need nothing) */
  function center() {
    $$(".mv__in").forEach(function (n) {
      n.style.translate = "";
      if (getComputedStyle(n).position !== "absolute" || !n.offsetWidth) return;
      var x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      $$(".m-pc", n).forEach(function (p) {
        if (!p.offsetWidth) return;
        x0 = Math.min(x0, p.offsetLeft); y0 = Math.min(y0, p.offsetTop);
        x1 = Math.max(x1, p.offsetLeft + p.offsetWidth); y1 = Math.max(y1, p.offsetTop + p.offsetHeight);
      });
      if (x1 < x0) return;
      var dx = (n.offsetWidth - (x1 - x0)) / 2 - x0, dy = (n.offsetHeight - (y1 - y0)) / 2 - y0;
      n.style.translate = dx.toFixed(1) + "px " + dy.toFixed(1) + "px";
    });
  }
  window.mvCenter = center;
  center();
  if (document.fonts) document.fonts.ready.then(center);
  addEventListener("resize", center);

  /* ... and, as on the home page, their pieces float in and assemble as the plate reaches the middle of the screen */
  var plates = reduce ? [] : $$(".mv__c");
  plates.forEach(function (c) {
    var pcs = $$(".m-pc", c);
    pcs.forEach(function (p, k) {
      var a = 0.9 + k * 2.4, r = 5 + (k % 3) * 3.5;
      p._f = { x: Math.cos(a) * r, y: Math.sin(a) * r * 0.8, r: (k % 2 ? 1 : -1) * (5 + (k % 3) * 4), k: k };
    });
    c._pcs = pcs;
  });
  function assemble() {
    var vh = innerHeight;
    plates.forEach(function (c) {
      var r = c.getBoundingClientRect(); if (!r.height || r.bottom < -100 || r.top > vh + 100) return;
      var p = Math.max(0, Math.min(1, (vh * 0.95 - r.top) / (vh * 0.55))), n = c._pcs.length;
      c.style.setProperty("--p", p.toFixed(3));
      c._pcs.forEach(function (pc) {
        var f = pc._f, q = Math.max(0, Math.min(1, (p - f.k * 0.07) / (1 - (n - 1) * 0.07))), e = 1 - Math.pow(1 - q, 3), u = 1 - e;
        pc.style.transform = u < 0.001 ? "" : "translate(" + (f.x * u).toFixed(2) + "cqw," + (f.y * u).toFixed(2) + "cqw) rotate(" + (f.r * u).toFixed(2) + "deg) scale(" + (1 - 0.08 * u).toFixed(3) + ")";
        pc.style.opacity = (0.3 + 0.7 * e).toFixed(3);
      });
    });
  }
  if (plates.length) { addEventListener("scroll", function () { requestAnimationFrame(assemble); }, { passive: true }); addEventListener("resize", assemble); assemble(); }

  /* settle: section heads, cards, frames and the Before/After card arrive with a slight tilt that straightens out */
  if (reduce || !("IntersectionObserver" in window)) return;
  var pieces = $$(".cs-content .c2-sec__head, .cs-content .c2-card, .cs-content .c2-frame, .cs-content .c2-band, .cs-content .c2-outcome, .cs-content .c2-cta, .ih-ba, .cs-visual, .nxs__card");
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (!e.isIntersecting) return; e.target.classList.add("in"); io.unobserve(e.target); });
  }, { rootMargin: "0px 0px -8% 0px" });
  pieces.forEach(function (el, i) {
    if (el.getBoundingClientRect().top < innerHeight * 0.9) return;     /* already on screen: leave it be */
    el.classList.add("rv");
    el.style.setProperty("--rr", ((i % 2 ? 1 : -1) * (0.6 + (i % 3) * 0.4)).toFixed(2) + "deg");
    el.style.transitionDelay = ((i % 3) * 60) + "ms";
    io.observe(el);
  });
})();
