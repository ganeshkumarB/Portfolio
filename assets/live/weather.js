/* Copied from the live site (extras.js, the hero lake in the visitor's weather) by hand, 2026-12-20. Edits: the scene id (heroLake),
   the nav tag is created here and seated in .nav__utils, and with no reading kept the hero asks SunnyWeather.read() itself. */
/* The hero lake wears the visitor's weather. The weather is read once and kept in this browser
   ("sunny:wx", the same reading, never a new request or a location prompt); the lake uses that reading through the film's
   own table (SunnyWeather), so the two always agree. No reading (never loaded, location never found, older than 3 hours):
   the plain sunrise, and nothing is claimed. Only the weather changes the scene; day and night stay with the theme switch.
   For checking: ?weather=clear|partly|cloudy|drizzle|rain|heavy|storm|hail|snow|blizzard|fog|wind, as for the film. */
(function () {
  "use strict";
  var scene = document.getElementById("heroLake"), line = document.getElementById("heroWx");
  if (!scene || !scene.classList.contains("hero__scene--lake")) return;
  if (!line) { line = document.createElement("span"); line.className = "nav__wx"; line.id = "heroWx"; line.hidden = true; }   /* the tag is made here and seated in the nav once there is weather to show */
  var MAX_AGE = 3 * 3600000, F = /^en-(US|LR)\b|^my\b/i.test(navigator.language || "");
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches || document.documentElement.classList.contains("reduce-motion");
  function cached() {
    try { var c = JSON.parse(localStorage.getItem("sunny:wx") || "null"); if (c && c.v === 2 && c.rec && Date.now() - c.t < MAX_AGE) return c.rec; } catch (e) { /* ignore */ }
    return null;
  }
  /* one name for the scene, in the film's order: storm, snow, rain, fog, wind, then how cloudy */
  function kindOf(cl) {
    if (!cl || !cl.known) return null;
    if (cl.kind === "storm" || cl.kind === "snow" || cl.kind === "fog" || cl.kind === "wind") return cl.kind;
    if (cl.kind === "rain") return cl.sub === "drizzle" ? "drizzle" : cl.sub === "heavy" ? "heavy" : "rain";
    return cl.sub === "overcast" || cl.cloud >= 0.7 ? "cloudy" : cl.sub === "partly" ? "partly" : "clear";
  }
  var SAID = { clear: "Clear skies", partly: "Partly cloudy", cloudy: "Cloudy", drizzle: "Drizzle", rain: "Rain", heavy: "Heavy rain", storm: "Thunderstorm", snow: "Snow", fog: "Fog", wind: "Windy" };
  function said(cl, k) {
    if (k === "storm" && cl.sub === "hail") return "Hailstorm";
    if (k === "snow" && cl.sub === "blizzard") return "Blizzard";
    if (k === "clear" && cl.heat) return "Hot and clear";
    if (k === "clear" && cl.frost) return "Clear and frosty";
    return SAID[k];
  }
  /* ---- the layers: drawn once, only for the weather there is ---- */
  /* clouds: three cumulus shapes built from overlapping puffs on a flat base, shaded light on top and darker underneath
     (the colours come from the weather, so the same cloud is white on a bright day and slate in a storm), with a soft
     highlight on the sunny side. Each one gets its own ids so the shading never leaks between them. */
  var PUFFS = [
    { c: [[55, 60, 25], [88, 44, 33], [127, 49, 29], [158, 62, 20]], base: [30, 58, 146, 22] },
    { c: [[38, 64, 19], [70, 50, 27], [106, 41, 32], [141, 50, 26], [170, 64, 16]], base: [24, 60, 160, 20] },
    { c: [[70, 56, 24], [101, 36, 35], [134, 54, 25]], base: [48, 58, 110, 22] }
  ];
  var cuid = 0;
  function cloud(v) {
    var P = PUFFS[v % PUFFS.length], id = "wxc" + (++cuid), shapes = "", hi = "";
    P.c.forEach(function (c) { shapes += '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="' + c[2] + '"/>'; });
    var top = P.c.reduce(function (m, c) { return c[1] - c[2] < m[1] - m[2] ? c : m; }); /* one soft light across the crown, not a shine on every puff */
    hi = '<ellipse cx="' + (top[0] - 8) + '" cy="' + (top[1] - top[2] * 0.35) + '" rx="' + (top[2] * 1.9) + '" ry="' + (top[2] * 0.6) + '"/>';
    shapes += '<rect x="' + P.base[0] + '" y="' + P.base[1] + '" width="' + P.base[2] + '" height="' + P.base[3] + '" rx="11"/>';
    return '<svg viewBox="0 0 200 84" preserveAspectRatio="xMidYMax meet" aria-hidden="true"><defs>' +
      '<linearGradient id="' + id + 'g" gradientUnits="userSpaceOnUse" x1="0" y1="4" x2="0" y2="80"><stop class="c-s1" offset="0"/><stop class="c-s2" offset="0.55"/><stop class="c-s3" offset="1"/></linearGradient>' +
      '<clipPath id="' + id + 'k">' + shapes + "</clipPath></defs>" +
      '<g class="c-body" fill="url(#' + id + 'g)">' + shapes + "</g>" +
      '<g class="c-hi" clip-path="url(#' + id + 'k)">' + hi + "</g>" +
      '<rect class="c-base" clip-path="url(#' + id + 'k)" x="0" y="70" width="200" height="14"/></svg>';
  }
  function rnd(i, k) { var x = Math.sin(i * 12.9898 + k * 78.233) * 43758.5453; return x - Math.floor(x); } /* the same "random" every visit */
  function el(cls, style, html) { var e = document.createElement("span"); e.className = cls; if (style) e.setAttribute("style", style); if (html) e.innerHTML = html; return e; }
  function draw(k) {
    var back = el("lk-wx lk-wx--back"), front = el("lk-wx lk-wx--front"), i;
    /* the four kinds of rain are four different days: a light drizzle with the sun still out (and a faint rainbow),
       steady rain under grey cloud, heavy rain that hides the far hills and splashes on the jetty, and a storm with
       low dark cloud, driven rain, two lightning bolts and a choppy lake */
    var RAIN = {
      drizzle: { drops: 46, h: [6, 10], w: 1, t: [1.0, 1.4], sl: 0.06, rings: 5, clouds: 3, cw: [130, 200], cy: [210, 290], curtains: 0, splash: 0, caps: 0 },
      rain:    { drops: 90, h: [14, 24], w: 1.35, t: [0.62, 0.86], sl: 0.14, rings: 11, clouds: 3, cw: [170, 260], cy: [185, 265], curtains: 2, splash: 6, caps: 0 },
      heavy:   { drops: 160, h: [22, 34], w: 1.7, t: [0.44, 0.6], sl: 0.22, rings: 18, clouds: 4, cw: [210, 320], cy: [170, 240], curtains: 3, splash: 14, caps: 6 },
      storm:   { drops: 190, h: [26, 42], w: 1.8, t: [0.36, 0.5], sl: 0.36, rings: 18, clouds: 5, cw: [240, 360], cy: [160, 230], curtains: 4, splash: 16, caps: 12 }
    }[k];
    var clouds = RAIN ? RAIN.clouds : ({ partly: 2, cloudy: 5, snow: 4, fog: 0, wind: 3 }[k] || 0);
    var cw = RAIN ? RAIN.cw : [150, 290], cy = RAIN ? RAIN.cy : [165, 275];
    function span(r, i, j) { return r[0] + rnd(i, j) * (r[1] - r[0]); }
    /* two depths: far clouds sit higher, smaller and paler and drift slower; near ones are full size */
    for (i = 0; i < clouds; i++) {
      var far = clouds > 2 && i % 2 === 1, w = Math.round(span(cw, i, 3) * (far ? 0.68 : 1)), y = Math.round(span(cy, i, 2) + (far ? 34 : 0));
      back.appendChild(el("wx-cloud" + (far ? " wx-cloud--far" : "") + (k === "storm" ? " wx-cloud--storm" : ""),
        "left:" + (clouds <= 2 ? [30, 74][i] : 10 + (i / (clouds - 1)) * 80 + (rnd(i, 1) - 0.5) * 10).toFixed(1) + "%;bottom:calc(" + y + " * var(--lu));--w:" + w + ";--d:" + (-rnd(i, 4) * 40).toFixed(1) + "s", cloud(i + Math.floor(rnd(i, 30) * 3))));
    }
    /* in heavy rain and storms the clouds join into one low deck along the horizon */
    if (k === "rain" || k === "heavy" || k === "storm") back.insertBefore(el("wx-deck wx-deck--" + k), back.firstChild);
    if (k === "fog") for (i = 0; i < 4; i++) back.appendChild(el("wx-fog", "bottom:calc(" + (110 + i * 34) + " * var(--lu));--d:" + (-i * 9) + "s"));
    if (RAIN) {
      if (k === "drizzle") back.insertBefore(el("wx-bow", "", '<svg viewBox="0 0 200 100" aria-hidden="true"><path d="M8 100A92 92 0 0 1 192 100" stroke="#f3a6a0"/><path d="M15 100A85 85 0 0 1 185 100" stroke="#f6d27a"/><path d="M22 100A78 78 0 0 1 178 100" stroke="#a9d8b0"/><path d="M29 100A71 71 0 0 1 171 100" stroke="#a8c4ec"/></svg>'), back.firstChild);
      for (i = 0; i < RAIN.curtains; i++) back.appendChild(el("wx-curtain", "left:" + (10 + i * (80 / Math.max(1, RAIN.curtains - 1)) + (rnd(i, 21) - 0.5) * 8).toFixed(1) + "%;--w:" + Math.round(120 + rnd(i, 22) * 120) + ";--d:" + (-rnd(i, 23) * 6).toFixed(2) + "s;--sk:" + (-RAIN.sl * 45).toFixed(1) + "deg"));
      if (k === "heavy" || k === "storm") for (i = 0; i < 2; i++) back.appendChild(el("wx-fog wx-fog--rain", "bottom:calc(" + (128 + i * 26) + " * var(--lu));--d:" + (-i * 11) + "s"));
      for (i = 0; i < RAIN.drops; i++) front.appendChild(el("wx-drop", "left:" + (rnd(i, 5) * 112 - 6).toFixed(2) + "%;--d:" + (-rnd(i, 6) * 1.4).toFixed(2) + "s;--t:" + span(RAIN.t, i, 7).toFixed(2) + "s;--h:" + Math.round(span(RAIN.h, i, 8)) + ";--dw:" + RAIN.w + ";--sl:" + RAIN.sl));
      for (i = 0; i < RAIN.rings; i++) front.appendChild(el("wx-ring", "left:" + (4 + rnd(i, 9) * 92).toFixed(1) + "%;bottom:calc(" + Math.round(8 + rnd(i, 10) * 110) + " * var(--lu));--d:" + (-rnd(i, 11) * 2.4).toFixed(2) + "s;--rt:" + (k === "drizzle" ? 3.2 : k === "rain" ? 2.4 : 1.7) + "s"));
      for (i = 0; i < RAIN.splash; i++) front.appendChild(el("wx-splash", "left:calc((50% + 128 * var(--lu)) * " + (0.04 + rnd(i, 24) * 0.94).toFixed(3) + ");--d:" + (-rnd(i, 25) * 1.2).toFixed(2) + "s"));
      for (i = 0; i < RAIN.caps; i++) front.appendChild(el("wx-whitecap", "left:" + (4 + rnd(i, 26) * 92).toFixed(1) + "%;bottom:calc(" + Math.round(12 + rnd(i, 27) * 100) + " * var(--lu));--d:" + (-rnd(i, 28) * 3).toFixed(2) + "s"));
    }
    var flakes = { snow: 70 }[k] || 0;
    for (i = 0; i < flakes; i++) front.appendChild(el("wx-flake", "left:" + (rnd(i, 12) * 100).toFixed(2) + "%;--d:" + (-rnd(i, 13) * 9).toFixed(2) + "s;--t:" + (6 + rnd(i, 14) * 5).toFixed(2) + "s;--s:" + (3 + rnd(i, 15) * 4).toFixed(1) + ";--x:" + Math.round(-30 + rnd(i, 16) * 60)));
    if (k === "wind") for (i = 0; i < 9; i++) front.appendChild(el(i % 3 ? "wx-gust" : "wx-leaf", "bottom:calc(" + Math.round(70 + rnd(i, 17) * 190) + " * var(--lu));--d:" + (-rnd(i, 18) * 6).toFixed(2) + "s;--t:" + (3.4 + rnd(i, 19) * 2.4).toFixed(2) + "s"));
    if (k === "snow") front.appendChild(el("wx-cap"));
    if (k === "storm") { /* two strikes on their own clocks, each lighting the sky */
      var BOLT = '<svg viewBox="0 0 40 120" aria-hidden="true"><path d="M24 0L6 58H20L10 120L36 44H22L32 0Z"/></svg>';
      front.appendChild(el("wx-flash", "--fd:2s")); front.appendChild(el("wx-flash", "--fd:6.4s"));
      front.appendChild(el("wx-bolt", "left:76%;top:40%;--fd:2s", BOLT)); front.appendChild(el("wx-bolt wx-bolt--b", "left:18%;top:44%;--fd:6.4s", BOLT));
    }
    var veil = el("lk-veil");
    var sun = scene.querySelector(".lk-water"), slot = document.getElementById("heroPup");
    scene.insertBefore(back, sun);                       /* clouds and fog sit in the sky, behind the water and the jetty */
    scene.insertBefore(veil, slot);                       /* the grey of the day goes over the lake, under the two of them */
    scene.appendChild(front);                             /* what falls is in front of everything */
    function size() { front.style.setProperty("--fall", front.offsetHeight + "px"); }
    size(); window.addEventListener("resize", size);
  }
  /* the icon for each weather, drawn in the site's ink-and-sun style; clear shows a sun by day and a moon in dark mode */
  var CL_P = '<path class="i-cloud" d="M7.2 18.5h9.6a3.7 3.7 0 0 0 .4-7.38A5.2 5.2 0 0 0 7.4 9.9a3.3 3.3 0 0 0-.2 8.6z"/>';
  function icon(k) {
    var sun = '<g class="i-sun"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/></g>',
      moon = '<path class="i-moon" d="M15.6 4.2a7.6 7.6 0 1 0 4.2 12.6 6.2 6.2 0 0 1-4.2-12.6z"/>', b;
    if (k === "clear") b = sun + moon;
    else if (k === "partly") b = '<g transform="translate(-3 -3) scale(.78)">' + sun + "</g>" + '<g transform="translate(2.5 2)">' + CL_P + "</g>";
    else if (k === "cloudy") b = '<g transform="translate(0 -1.5)">' + CL_P + "</g>";
    else if (k === "fog") b = '<path class="i-line" d="M4 9h16M6 13h12M4 17h16"/>';
    else if (k === "wind") b = '<path class="i-line" d="M3 9h11a2.6 2.6 0 1 0-2.6-2.6M3 13h15a2.8 2.8 0 1 1-2.8 2.8M3 17h7"/>';
    else {
      b = '<g transform="translate(0 -4)">' + CL_P + "</g>";
      if (k === "storm") b += '<path class="i-bolt" d="M12.8 15.2l-2.6 4h2.4l-1.2 3.4 3.8-4.8h-2.4l1.4-2.6z"/>';
      else if (k === "snow") b += '<g class="i-flake"><circle cx="8.5" cy="18.6" r="1.1"/><circle cx="12.5" cy="20.4" r="1.1"/><circle cx="16.5" cy="18.6" r="1.1"/></g>';
      else b += '<path class="i-drop" d="M8.8 16.6l-1 2.6M12.6 16.6l-1 2.6M16.4 16.6l-1 2.6' + (k === "heavy" ? "M10.7 20l-.8 2M14.5 20l-.8 2" : "") + '"/>';
    }
    return '<svg class="nav__wx-ico" viewBox="0 0 24 24" aria-hidden="true">' + b + "</svg>";
  }
  var done = false;
  function apply(rec) {
    if (done || !window.SunnyWeather) return false;
    var cl = rec ? window.SunnyWeather.climate(rec) : null, k = kindOf(cl);
    if (!k) return false;
    done = true;
    document.body.setAttribute("data-wx", k);
    if (k !== "clear") draw(k);
    if (line) { /* in the nav: a small weather icon, the temperature, and what it is ("Clear skies / near you") */
      var deg = cl.temp == null ? null : Math.round(F ? cl.temp * 9 / 5 + 32 : cl.temp), name = said(cl, k);
      line.innerHTML = icon(k) + (deg == null ? "" : '<span class="nav__wx-deg">' + deg + '<span class="nav__wx-unit">°' + (F ? "F" : "C") + "</span></span>") +
        '<span class="nav__wx-txt"><b></b><i>near you</i></span>';
      line.querySelector("b").textContent = name;
      line.setAttribute("aria-label", name + " near you" + (deg == null ? "" : ", " + deg + "°" + (F ? "F" : "C")));
      line.hidden = false;
      /* the tag belongs at the front of the nav's controls */
      (function seat(n) {
        var right = document.querySelector(".nav__utils");
        if (right) { if (line.parentNode !== right) right.insertBefore(line, right.firstChild); return; }
        if (n > 0) setTimeout(function () { seat(n - 1); }, 150);
      })(20);
    }
    return true;
  }
  function start() {
    var t = window.SunnyWeather && window.SunnyWeather.test();
    if (t !== undefined) { apply(t); return; }           /* a test weather; "offline" (null) keeps the plain sunrise */
    if (apply(cached())) return;
    /* nothing kept yet: ask once (the loading film no longer does, in this edition). No answer: the plain sunrise stays. */
    if (window.SunnyWeather && window.SunnyWeather.read) window.SunnyWeather.read().then(function (rec) { apply(rec); }, function () { /* keep the sunrise */ });
  }
  if (reduced) document.body.classList.add("wx-still");
  start();
})();
