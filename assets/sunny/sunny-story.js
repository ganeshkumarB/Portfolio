/* Sunny & Puppy: the loading screen. While the site loads, Sunny and Puppy play together in a little
   world that matches the real weather and the local time where the visitor is: a ball in the meadow
   when it is clear, a rope toy under a grey sky, puddle jumping in the rain, a snowball in the snow,
   leaves in the wind, and a yarn ball by the window, safe indoors, when there is a thunderstorm.
   Morning, afternoon, evening and night light the world; that is separate from the weather. One
   session, one scene: it is chosen once, before anything is shown, and never changes on screen.

   The style is "Sun disc": a quiet backdrop lit by the time of day, one large disc behind the two of
   them that tells the weather at a glance (sun, moon, cloud, rain, snow, wind, storm), and a low
   ink-outlined platform they stand on; minimal, in the site's own white, greys and yellow. Sunny and
   Puppy are the site's own artwork (Sunny.art, Puppy.art), with their own faces, blinks, tail and
   breathing; only weather clothes are added on top.

   The progress bar is the real loading: the page's own document, images, stylesheets and fonts, the
   weather check and the characters. It stays on screen for 4 s (SHOW_MS), the sun rising over that time but
   never ahead of the real loading, and fades out once both are done (10 s at most). Skip with the button or Escape.

   It shows on the first page of a browser session (sessionStorage "sunny:loader"); add ?story to the
   address to see it again. Reduced motion shows the scene still. Loaded as the first script in <body>,
   synchronously, so the screen is up before the page paints. For checking: &hold=1 keeps it on screen,
   SunnyStory.state() / .weather() in the console; the weather test parameters are listed further down. */
(function () {
  "use strict";
  var doc = document, html = doc.documentElement, win = window;
  var qs = (function () { try { return new URLSearchParams(location.search); } catch (e) { return { has: function () { return false; }, get: function () { return null; } }; } })();
  function pref(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* ignore */ } }
  function sess(k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } }
  /* the weather, for the rest of the page (the home hero dresses its lake in it): the same table as this film's and the
     same ?weather= test names, so the two never disagree. Set up before the early returns below, which skip the film but not this. */
  win.SunnyWeather = {
    test: function () { var ow = qs.get("weather"); if (!ow) return undefined; return ow === "offline" ? null : synth(ow); },
    climate: function (rec) { return climateOf(rec, "midday"); },
    /* Portfolio Motion edit: the film does not run in this edition, so the hero asks for the reading (one request, kept as "sunny:wx") */
    read: function () { if (!WX) WX = { done: false, src: "time", loc: "none", rec: null, err: null, fetchedAt: 0, pending: null, last: null };
      if (!win.fetch || navigator.onLine === false) return Promise.reject(new Error("offline")); return getWeather(); }
  };
  if (win.__pmLoader) return; /* Portfolio Motion edit: the loading screen is assets/loader/loader.js now */
  var force = qs.has("story");
  if (!force && sess("sunny:loader") === "1") return;
  if (!force && pref("pref:sunny") === "off") return; /* the visitor sent the mascots away */
  if (!doc.body) return;
  var SELF = (doc.currentScript && doc.currentScript.src) || "sunny-story.js";
  var reduced = (win.matchMedia && win.matchMedia("(prefers-reduced-motion: reduce)").matches) || pref("pref:motion") === "reduce";
  var hold = qs.has("hold");
  if (pref("theme") === "dark") html.setAttribute("data-theme", "dark");
  var T0 = Date.now(), W = 1600, H = 900, GY = 760;
  /* the screen stays at least SHOW_MS so the scene can be seen; the sun rises over that time, never ahead of the real loading,
     and the site opens when both are done (MAX_MS at most, so a slow resource never holds it back). Skip always works. */
  var SHOW_MS = 4000, MAX_MS = 10000;

  /* ===================================================================== styles */
  var CSS = `
html.sl-on { overflow: hidden !important; }
html.sl-on body > .sunny, html.sl-on body > .puppy, html.sl-on .to-top { visibility: hidden !important; }
.sl { position: fixed; inset: 0; z-index: 2147483000; overflow: hidden; color: #fff; background: var(--slBg, #0d1628); font-family: "Inter", system-ui, sans-serif; transition: opacity 0.9s ease; -webkit-user-select: none; user-select: none; }
.sl.is-out { opacity: 0; pointer-events: none; }
.sl-world { position: absolute; left: 0; top: 0; width: 1600px; height: 900px; transform-origin: 0 0; opacity: 0; transition: opacity 0.7s ease; }
.sl-world.is-on { opacity: 1; }
.sl-cam > svg { position: absolute; left: 0; top: 0; overflow: visible; }
.sl-cam { position: absolute; inset: 0; transform-origin: 50% 70%; }
.sl-cam.is-push { animation: sl-push 30s cubic-bezier(0.25, 0.1, 0.25, 1) forwards; }
@keyframes sl-push { from { transform: scale(1); } to { transform: scale(1.04); } }
/* ---- the world's moving parts: all slow, all seamless ---- */
.w-drift { animation: w-drift 26s ease-in-out infinite alternate; }
.w-drift2 { animation: w-drift 34s ease-in-out infinite alternate-reverse; }
@keyframes w-drift { from { transform: translateX(-26px); } to { transform: translateX(26px); } }
.w-tw { animation: w-tw 3s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: center; }
@keyframes w-tw { from { opacity: 0.35; transform: scale(0.8); } to { opacity: 1; transform: scale(1.05); } }
/* ---- the two of them ---- */
.sl-actor { position: absolute; left: 0; top: 0; will-change: transform; }
.sl-pose { position: absolute; inset: 0; transform-origin: 50% 93%; will-change: transform; }
html body .sl-actor .sunny, html body .sl-actor .puppy { display: block !important; visibility: visible !important; position: absolute; inset: 0; width: 100%; height: 100%; right: auto; bottom: auto; z-index: auto; pointer-events: none; transition: none; filter: brightness(var(--charB, 1)); }
.sl-actor .sunny__char, .sl-actor .puppy__char { position: absolute; inset: 0; width: 100%; height: 100%; right: auto; bottom: auto; opacity: 1 !important; transform: none !important; translate: none !important; transition: none !important; pointer-events: none; cursor: default; }
.sl-actor .sunny__svg, .sl-actor .puppy__svg { width: 100%; height: 100%; transform: none !important; }
.sl-actor .s-shadow, .sl-actor .p-shadow { opacity: 0; }
.sunny .sl-cos { display: none; }
.sunny.sl-cos-on .sl-cos { display: inline; }
.sunny.sl-cos-rain .s-foot { fill: #2a3d66; }
.sunny.sl-cos-snow .s-foot { fill: #6b4a30; }
.sunny.sl-cos-snow .s-arm ellipse { fill: #de364d; }
.sunny.sl-cos-wind .s-foot { fill: #2f3640; }
.sunny.sl-gust .s-sprout { animation: sl-gust 0.7s ease-in-out infinite alternate !important; }
@keyframes sl-gust { from { transform: rotate(8deg); } to { transform: rotate(18deg); } }
.sunny.sl-reach .s-arm--r { animation: none !important; transform: rotate(-70deg) !important; transition: transform 0.4s ease; }
.sunny.sl-hold .s-arm--l { animation: none !important; transform: rotate(24deg) !important; }
.sunny.sl-push .s-arm--l, .sunny.sl-push .s-arm--r { animation: none !important; }
.sunny.sl-push .s-arm--l { transform: rotate(40deg) !important; }
.sl-scarf { display: block; pointer-events: none; } /* only added in the cold */
.sl-shadow { position: absolute; left: 0; top: 0; width: 100px; height: 20px; margin: -10px 0 0 -50px; border-radius: 50%; background: radial-gradient(closest-side, rgba(20, 16, 30, 0.3), rgba(20, 16, 30, 0)); will-change: transform; }
.sl-prop { position: absolute; left: 0; top: 0; overflow: visible; will-change: transform; }
/* Puppy's drawing is cut into parts (head, ears, tail) so it can move on the site; at this size a moving head or ear opens a seam,
   so here they stay still. The tail keeps its own wag, re-cut so it swings behind his hip (see retail). He still hops, breathes,
   blinks and changes face. */
.sl-pup .p-head, .sl-pup .p-head-art, .sl-pup .p-ear--l, .sl-pup .p-ear--r { animation: none !important; transform: none !important; transition: none !important; }
.sl-pup .sl-lids { fill: #38363C; opacity: 0; } .sl-pup .sl-lash { opacity: 0; }
.sl-pup .puppy.is-blink .sl-lids, .sl-pup .puppy.is-blink .sl-lash, .sl-pup .puppy[data-emotion="happy"] .sl-lids { opacity: 1; }
/* ---- the loading UI ---- */
.sl-fx { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
.sl-scrim { display: none; }
.sl-ui { position: absolute; left: 50%; bottom: max(28px, calc(6vh / var(--z, 1))); width: min(520px, calc(calc(100vw / var(--z, 1)) - 32px)); transform: translateX(-50%); display: flex; flex-direction: column; align-items: center; text-align: center; }
/* the line under the scene is a pill, like the home page's labels: the weather, then how far along it is */
.sl-cap { display: inline-flex; align-items: center; gap: 10px; margin: 0; padding: 10px 18px 10px 12px; border: 1px solid rgba(235, 229, 214, 0.9); border-radius: 999px; background: rgba(255, 253, 249, 0.92); color: #15161a; font-size: 14px; font-weight: 500; line-height: 1.4; letter-spacing: 0; box-shadow: 0 14px 30px -22px rgba(80, 60, 10, 0.5); -webkit-backdrop-filter: blur(8px); backdrop-filter: blur(8px); }
.sl-cap svg { width: 18px; height: 18px; flex: none; }
.sl-dot { opacity: 0.4; }
.sl-pct { min-width: 4ch; padding: 3px 8px; border-radius: 999px; background: #ffd54a; color: #15161a; font-family: "JetBrains Mono", ui-monospace, monospace; font-size: 12px; font-weight: 600; font-variant-numeric: tabular-nums; }
.sl-skip { position: absolute; top: max(16px, calc(3vh / var(--z, 1))); right: max(16px, calc(3vw / var(--z, 1))); display: inline-flex; align-items: center; gap: 8px; padding: 9px 16px; border-radius: 999px; border: 1px solid rgba(235, 229, 214, 0.9); background: rgba(255, 253, 249, 0.88); color: #15161a; font: 600 13px/1 "Inter", system-ui, sans-serif; cursor: pointer; -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px); }
.sl-skip:hover { background: #15161a; border-color: #15161a; color: #fff; }
.sl-skip:focus-visible { outline: 2px solid #ffc93c; outline-offset: 2px; }
.sl:not(.is-light) .sl-cap { background: rgba(15, 22, 38, 0.82); border-color: rgba(35, 44, 66, 0.95); color: #eef1f7; }
.sl:not(.is-light) .sl-skip { background: rgba(15, 22, 38, 0.78); border-color: rgba(35, 44, 66, 0.95); color: #eef1f7; }
.sl:not(.is-light) .sl-skip:hover { background: #eef1f7; color: #0b101c; }
.sl.is-light { color: #15161a; }
.sl-sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
@media (max-width: 640px) { .sl-ui { bottom: max(28px, calc(5vh / var(--z, 1))); } .sl-cap { font-size: 13px; flex-wrap: wrap; justify-content: center; border-radius: 22px; } .sl-dot { display: none; } }
.sl.is-still *, .sl.is-still .sl-cam { animation: none !important; transition: none !important; }
`;
  var style = doc.createElement("style"); style.textContent = CSS; (doc.head || html).appendChild(style);
  var DOM = '<div class="sl-world" data-r="world" role="img"><div class="sl-cam" data-r="cam"></div></div>' +
    '<canvas class="sl-fx" data-r="fx" aria-hidden="true"></canvas>' +
    '<div class="sl-scrim" aria-hidden="true"></div>' +
    '<button type="button" class="sl-skip" data-r="skip">Skip <span aria-hidden="true">→</span></button>' +
    /* the loading itself is the sun rising in the disc; underneath, one quiet line: the weather and how far along it is */
    '<div class="sl-ui"><p class="sl-cap"><span data-r="icon" aria-hidden="true"></span><span data-r="note">Checking the sky near you…</span><span class="sl-dot" aria-hidden="true">·</span><span class="sl-pct" data-r="pct" aria-hidden="true">0%</span></p>' +
    '<div class="sl-sr" role="progressbar" aria-label="Loading the site" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0" data-r="bar"><span data-r="label">Loading the site</span></div></div>' +
    '<p class="sl-sr" aria-live="polite" data-r="live"></p>';
  var root = doc.createElement("div"); root.className = "sl"; root.setAttribute("role", "region"); root.setAttribute("aria-label", "Loading");
  root.innerHTML = DOM;
  if (reduced) root.classList.add("is-still");
  var R = {}; Array.prototype.forEach.call(root.querySelectorAll("[data-r]"), function (e) { R[e.getAttribute("data-r")] = e; });
  html.classList.add("sl-on");
  doc.body.insertBefore(root, doc.body.firstChild);
  /* until the scene is chosen, the screen is a quiet sky for the time of day (never empty) */
  (function () { var h = new Date().getHours(), dark = h < 6 || h >= 19; root.style.setProperty("--slBg", dark ? "#141829" : "#ffffff"); root.classList.toggle("is-light", !dark); })();

  /* ===================================================================== the real weather and the local time
     Weather → climate, decided from real readings only, by one fixed table (climateOf); the time of day only lights it.
     Where: the browser's own location when the visitor has already allowed it for this site (this never asks).
     If that is denied, not yet asked, unavailable or slower than 1.5 s, the city of the device's time zone (looked up
     once a day); if there is no place at all, the scene is lit by the device clock and claims no weather.
     What: one Open-Meteo request (free, no key): condition, temperature and feels-like, cloud cover, precipitation
     (rain, showers, snow), wind speed, gusts and direction, and today's sunrise and sunset in the place's own time
     zone. A field the service does not send is left out, and its effect with it. Coordinates are rounded to about
     1 km and kept only in this browser.
     Freshness: Open-Meteo updates every 15 minutes. A reading younger than that is used as it is; an older one (up to
     3 hours) is used at once, so nothing waits, while a fresh one is fetched for next time; anything older is thrown away.
     For checking: &weather=clear|partly|cloudy|drizzle|rain|heavy|storm|hail|snow|blizzard|fog|wind|heat|cold|frost|clearing|offline,
     &time=sunrise|morning|midday|afternoon|sunset|evening|night|latenight, &wind=DEGREES, &lat=..&lon=.. (the real
     weather there), &loc=denied|unavailable|timeout|prompt, &api=fail, &net=fail, &stale=1, and SunnyStory.weather(). */
  var WX = { done: false, src: "time", loc: "none", rec: null, err: null, fetchedAt: 0, pending: null, last: null };
  var hour = new Date().getHours();
  var FRESH = 15 * 60000, STALE_MAX = 3 * 3600000;
  var UNIT_F = /^en-(US|LR)\b|^my\b/i.test(navigator.language || "");
  var PHASES = ["sunrise", "morning", "midday", "afternoon", "sunset", "evening", "night", "latenight"];
  function num(v) { return typeof v === "number" && isFinite(v) ? v : null; }
  function mins(s) { var m = /T(\d\d):(\d\d)/.exec(s || ""); return m ? +m[1] * 60 + +m[2] : null; }
  /* one reading, as the service sent it */
  function readRec(j, src) {
    var c = j && j.current; if (!c || c.weather_code == null) throw new Error("no current weather");
    var d = j.daily || {}, off = num(j.utc_offset_seconds);
    if (off != null && c.time) { var obs = Date.parse(c.time + "Z") - off * 1000; if (isFinite(obs) && Date.now() - obs > STALE_MAX) throw new Error("stale reading"); }
    return { code: c.weather_code, temp: num(c.temperature_2m), feels: num(c.apparent_temperature), cloud: num(c.cloud_cover), precip: num(c.precipitation), rain: num(c.rain), showers: num(c.showers), snow: num(c.snowfall),
      wind: num(c.wind_speed_10m), gust: num(c.wind_gusts_10m), dir: num(c.wind_direction_10m), isDay: c.is_day, offset: off, tz: j.timezone || "",
      sunrise: mins(d.sunrise && d.sunrise[0]), sunset: mins(d.sunset && d.sunset[0]), recent: recentRain(j.hourly, c.time), src: src };
  }
  /* rain in the last three hours (up to the current hour), for "clearing after rain"; null when the service did not say */
  function recentRain(h, now) {
    if (!h || !h.time || !h.precipitation) return null;
    var sum = 0, seen = false; for (var i = 0; i < h.time.length; i++) if (h.time[i] <= now && h.precipitation[i] != null) { sum += h.precipitation[i]; seen = true; }
    return seen ? sum : null;
  }
  /* test readings for ?weather=, shaped like the service's */
  function synth(name) {
    var b = { code: 0, temp: 18, feels: 18, cloud: 8, precip: 0, rain: 0, showers: 0, snow: 0, wind: 8, gust: 14, dir: qs.has("wind") && isFinite(parseFloat(qs.get("wind"))) ? parseFloat(qs.get("wind")) : 80, isDay: 1, offset: null, sunrise: null, sunset: null, src: "override" };
    var o = { clear: {}, partly: { code: 2, cloud: 55 }, cloudy: { code: 3, cloud: 95 }, overcast: { code: 3, cloud: 100 }, drizzle: { code: 53, cloud: 100, precip: 0.1, rain: 0.1 }, rain: { code: 63, cloud: 100, precip: 0.6, rain: 0.6 },
      heavy: { code: 65, cloud: 100, precip: 2.4, rain: 2.4 }, storm: { code: 95, cloud: 100, precip: 1.4, wind: 36, gust: 64 }, hail: { code: 96, cloud: 100, precip: 1.6, wind: 34, gust: 60 }, snow: { code: 73, cloud: 100, temp: -2, feels: -6, snow: 0.4 },
      blizzard: { code: 75, cloud: 100, temp: -7, feels: -15, snow: 0.9, wind: 46, gust: 72 }, fog: { code: 45, cloud: 100, temp: 9, feels: 8 }, wind: { code: 1, cloud: 30, wind: 42, gust: 63 }, heat: { code: 0, cloud: 4, temp: 41, feels: 45 }, cold: { code: 1, cloud: 20, temp: 2, feels: -1 }, frost: { code: 0, cloud: 5, temp: -4, feels: -8 }, clearing: { code: 2, cloud: 45, recent: 1.4 } }[name];
    if (!o) return null;
    for (var k in o) b[k] = o[k];
    return b;
  }
  /* the time at the place itself (its own time zone when the service gave it), in minutes since midnight */
  function localMinutes(rec) {
    var now = new Date();
    if (rec && rec.offset != null) { var u = new Date(now.getTime() + rec.offset * 1000); return u.getUTCHours() * 60 + u.getUTCMinutes() + u.getUTCSeconds() / 60; }
    return now.getHours() * 60 + now.getMinutes() + now.getSeconds() / 60;
  }
  function phaseOf(m, sr, ss) {
    if (sr == null || ss == null || ss - sr < 120) { sr = 390; ss = 1110; } /* no sun times (offline, or polar day and night): a usual day */
    var noon = (sr + ss) / 2;
    if (m < sr - 30) return "latenight";
    if (m < sr + 45) return "sunrise";
    if (m < noon - 90) return "morning";
    if (m < noon + 90) return "midday";
    if (m < ss - 60) return "afternoon";
    if (m < ss + 20) return "sunset";
    if (m < ss + 90) return "evening";
    return "night";
  }
  function phaseNow() {
    var ot = qs.get("time");
    if (ot) return { day: "midday", dusk: "sunset", night: "night" }[ot] || (PHASES.indexOf(ot) >= 0 ? ot : "midday");
    var r = WX.rec; return phaseOf(localMinutes(r), r && r.sunrise, r && r.sunset);
  }
  /* ---- the table: a reading and a phase become one climate ---- */
  function climateOf(rec, phase) {
    var cl = { known: !!rec, phase: phase, dark: phase === "evening" || phase === "night" || phase === "latenight", kind: "clear", sub: "fair", rain: 0, snow: 0, wind: 0.2, wx: -0.35, cloud: 0.4, temp: null, feels: null, heat: false, cold: false };
    if (!rec) { cl.sub = "unknown"; return cl; }
    var c = rec.code, sp = rec.wind || 0, gu = rec.gust || 0, rate = rec.precip != null ? rec.precip * 4 : null; /* mm in the last 15 minutes, as mm per hour */
    cl.temp = rec.temp; cl.feels = rec.feels != null ? rec.feels : rec.temp;
    cl.cloud = rec.cloud != null ? rec.cloud / 100 : c >= 3 ? 1 : c === 2 ? 0.55 : c === 1 ? 0.25 : 0.05;
    cl.wind = Math.max(0.12, Math.min(1, Math.max(sp, gu * 0.6) / 45));
    if (rec.dir != null) cl.wx = -Math.sin(rec.dir * Math.PI / 180); /* where it blows to, east being to the right */
    function byRate(r) { return r < 0.5 ? 0.45 : r < 2.5 ? 0.8 : r < 7.6 ? 1.1 : 1.5; }
    if (c >= 95) { cl.kind = "storm"; cl.sub = c >= 96 ? "hail" : "thunder"; cl.rain = 1.5; }
    else if ((c >= 71 && c <= 77) || c === 85 || c === 86) { cl.kind = "snow"; cl.snow = { 71: 0.6, 73: 1, 75: 1.4, 77: 0.5, 85: 0.7, 86: 1.3 }[c] || 1; cl.sub = sp >= 40 || gu >= 60 ? "blizzard" : "snow"; if (cl.sub === "blizzard") cl.snow = Math.min(1.6, cl.snow + 0.3); }
    else if ((c >= 51 && c <= 67) || (c >= 80 && c <= 82)) {
      var base = c <= 57 ? (c >= 55 ? 0.6 : 0.45) : { 61: 0.75, 63: 1, 65: 1.45, 66: 0.75, 67: 1.45, 80: 0.75, 81: 1, 82: 1.5 }[c] || 1;
      cl.kind = "rain"; cl.rain = rate ? (base + byRate(rate)) / 2 : base; cl.sub = c <= 57 ? "drizzle" : cl.rain >= 1.3 ? "heavy" : "rain";
    } else if (c === 45 || c === 48) { cl.kind = "fog"; cl.sub = "fog"; }
    else if (sp >= 30 || gu >= 50) { cl.kind = "wind"; cl.sub = "wind"; }
    if (cl.kind === "clear") cl.sub = c === 3 || cl.cloud >= 0.85 ? "overcast" : c === 2 || cl.cloud >= 0.3 ? "partly" : "fair";
    if (cl.kind === "clear" && rec.recent != null && rec.recent >= 0.3 && !(rec.precip > 0)) cl.clearing = true; /* dry now, wet an hour ago */
    if ((cl.kind === "clear" || cl.kind === "wind") && cl.temp != null && cl.temp <= 0) cl.frost = true;
    if ((cl.kind === "clear" || cl.kind === "wind") && cl.feels != null && cl.feels >= 38 && !cl.dark) cl.heat = true; /* heat: shade, water, slow paws */
    if ((cl.kind === "clear" || cl.kind === "wind" || cl.kind === "fog") && cl.temp != null && cl.temp <= 3) cl.cold = true; /* cold and dry: winter clothes */
    return cl;
  }
  /* ---- where, and the reading: one request chain, shared by the first answer and every refresh ---- */
  function fetchJSON(url, ms) {
    if (qs.get("net") === "fail") return Promise.reject(new Error("network failure (test)"));
    var ctl = win.AbortController ? new AbortController() : null, t = ctl ? setTimeout(function () { ctl.abort(); }, ms) : 0;
    return fetch(url, ctl ? { signal: ctl.signal } : {}).then(function (r) { clearTimeout(t); if (!r.ok) throw new Error("http " + r.status); return r.json(); }, function (e) { clearTimeout(t); throw e; });
  }
  function browserPlace() {
    return new Promise(function (ok, no) {
      var force = qs.get("loc");
      if (force) { if (force === "timeout") { setTimeout(function () { no("timeout"); }, 1500); return; } return no(force === "prompt" ? "not asked" : force); }
      if (!navigator.geolocation || !navigator.permissions || !navigator.permissions.query) return no("unsupported");
      navigator.permissions.query({ name: "geolocation" }).then(function (st) {
        if (st.state !== "granted") return no(st.state === "denied" ? "denied" : "not asked");
        var over = false, timer = setTimeout(function () { if (!over) { over = true; no("timeout"); } }, 1500);
        navigator.geolocation.getCurrentPosition(function (p) { if (over) return; over = true; clearTimeout(timer); ok({ lat: p.coords.latitude, lon: p.coords.longitude, src: "location" }); },
          function (err) { if (over) return; over = true; clearTimeout(timer); no(err && err.code === 1 ? "denied" : err && err.code === 3 ? "timeout" : "unavailable"); },
          { timeout: 1500, maximumAge: 30 * 60000 });
      }, function () { no("unsupported"); });
    });
  }
  function zonePlace() {
    try { var c = JSON.parse(localStorage.getItem("sunny:loc") || "null"); if (c && c.v === 2 && Date.now() - c.t < 86400000) return Promise.resolve({ lat: c.lat, lon: c.lon, src: "zone" }); } catch (e) { /* ignore */ }
    var zone = ""; try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) { /* ignore */ }
    /* browsers still report some zones by their old names (Asia/Calcutta); search for the city's name today */
    var OLD = { Calcutta: "Kolkata", Saigon: "Ho Chi Minh City", Katmandu: "Kathmandu", Rangoon: "Yangon", Kiev: "Kyiv", Ulan_Bator: "Ulaanbaatar", Godthab: "Nuuk", Thimbu: "Thimphu", Dacca: "Dhaka", Ujung_Pandang: "Makassar", Ashkhabad: "Ashgabat", Macao: "Macau", Chungking: "Chongqing", Harbin: "Harbin", Kashgar: "Kashgar", Asmera: "Asmara", Faeroe: "Torshavn", Buenos_Aires: "Buenos Aires" };
    var last = zone.split("/").pop(), city = (OLD[last] || last).replace(/_/g, " ");
    if (!city || /^(UTC|GMT|Etc)/i.test(zone)) return Promise.reject(new Error("no time-zone city"));
    /* a place counts only if its clock reads like this device's: a "Calcutta" in South Africa does not */
    function sameClock(tz) { try { var o = { hour: "2-digit", minute: "2-digit", hourCycle: "h23" }, d = new Date(); return d.toLocaleTimeString("en-GB", Object.assign({ timeZone: tz }, o)) === d.toLocaleTimeString("en-GB", o); } catch (e) { return false; } }
    return fetchJSON("https://geocoding-api.open-meteo.com/v1/search?count=10&name=" + encodeURIComponent(city), 3000).then(function (g) {
      var hit = (g && g.results || []).filter(function (r) { return r.timezone === zone || sameClock(r.timezone); })[0]; if (!hit) throw new Error("no place for the time zone");
      var L = { lat: Math.round(hit.latitude * 100) / 100, lon: Math.round(hit.longitude * 100) / 100, src: "zone" };
      try { localStorage.setItem("sunny:loc", JSON.stringify({ v: 2, t: Date.now(), lat: L.lat, lon: L.lon })); } catch (e) { /* ignore */ }
      return L;
    });
  }
  function locate() {
    var la = parseFloat(qs.get("lat")), lo = parseFloat(qs.get("lon"));
    if (isFinite(la) && isFinite(lo)) { WX.loc = "test place"; return Promise.resolve({ lat: la, lon: lo, src: "test place" }); }
    return browserPlace().then(function (L) { WX.loc = "granted"; return L; }, function (why) { WX.loc = String(why); return zonePlace(); });
  }
  function forecast(L) {
    if (qs.get("api") === "fail") return Promise.reject(new Error("weather service failed (test)"));
    var url = "https://api.open-meteo.com/v1/forecast?latitude=" + L.lat.toFixed(2) + "&longitude=" + L.lon.toFixed(2) +
      "&current=weather_code,temperature_2m,apparent_temperature,cloud_cover,precipitation,rain,showers,snowfall,wind_speed_10m,wind_direction_10m,wind_gusts_10m,is_day&hourly=precipitation&past_hours=3&forecast_hours=1&daily=sunrise,sunset&forecast_days=1&timezone=auto";
    return fetchJSON(url, 4000).then(function (j) { if (j && j.error) throw new Error(j.reason || "weather service error"); return readRec(j, L.src); });
  }
  var inflight = null;
  function getWeather() {
    if (inflight) return inflight;
    inflight = locate().then(forecast).then(function (rec) {
      inflight = null; WX.err = null;
      if (rec.src !== "test place") try { localStorage.setItem("sunny:wx", JSON.stringify({ v: 2, t: Date.now(), rec: rec })); } catch (e) { /* ignore */ }
      return rec;
    }, function (e) { inflight = null; WX.err = String((e && e.message) || e); throw e; });
    return inflight;
  }
  /* the first answer: test overrides, then a cache, then the network; never waits more than 2.4 s. A late answer
     is not shown (the scene never changes once chosen); it is only kept in the cache for the next visit. */
  function resolveWeather() {
    var ow = qs.get("weather");
    function done(rec, src) { if (WX.done) return; WX.rec = rec; WX.src = src; WX.done = true; }
    if (ow) { var s = ow === "offline" ? null : synth(ow); if (!s) WX.err = ow === "offline" ? "offline (test)" : "unknown test weather"; return done(s, s ? "override" : "time"); }
    var c = null; try { c = JSON.parse(localStorage.getItem("sunny:wx") || "null"); } catch (e) { /* ignore */ }
    if (c && c.v === 2 && c.rec && !(qs.has("lat") && qs.has("lon"))) { /* a test place always asks the service */
      var age = Date.now() - c.t; if (qs.has("stale")) age = Math.max(age, FRESH + 1);
      if (age < FRESH) { WX.fetchedAt = c.t; return done(c.rec, "cache"); }
      if (age < STALE_MAX) { WX.fetchedAt = c.t; done(c.rec, "cache, refreshed for next time"); getWeather().then(null, function () { /* keep the old one */ }); return; }
    }
    if (!win.fetch || navigator.onLine === false) { WX.err = "offline"; return done(null, "time"); }
    getWeather().then(function (rec) { if (!WX.done) { WX.fetchedAt = Date.now(); done(rec, rec.src); } }, function () { done(null, "time"); });
    setTimeout(function () { if (!WX.done) { WX.err = WX.err || "no answer within 2.4 s"; done(null, "time"); } }, 2400);
  }
  resolveWeather();

  /* ===================================================================== the scene: one climate, one light */
  var LIGHTS = { sunrise: "morning", morning: "morning", midday: "day", afternoon: "day", sunset: "eve", evening: "eve", night: "night", latenight: "late" };
  var PART = { sunrise: "Morning", morning: "Morning", midday: "Afternoon", afternoon: "Afternoon", sunset: "Evening", evening: "Evening", night: "Night", latenight: "Night" };
  /* priority: thunderstorm, snow, rain, strong wind, cloudy, clear (climateOf already sorts them so); wind is also a layer */
  function sceneOf(cl) {
    var k = cl.kind, s = { kind: "cloudy", fog: false, rain: 0, snow: 0, wind: cl.wind, wx: cl.wx, known: cl.known, phase: cl.phase, light: LIGHTS[cl.phase] || "day", cold: !!cl.cold };
    if (!cl.known) s.kind = "cloudy"; /* no reading: the quiet garden, with no weather claimed */
    else if (k === "storm") { s.kind = "storm"; s.rain = Math.max(1.2, cl.rain); s.wind = Math.max(0.6, cl.wind); }
    else if (k === "snow") { s.kind = "snow"; s.snow = Math.max(0.45, cl.snow); }
    else if (k === "rain") { s.kind = "rain"; s.rain = Math.max(0.4, cl.rain); }
    else if (k === "wind") { s.kind = "wind"; s.wind = Math.max(0.7, cl.wind); }
    else if (k === "fog") { s.kind = "cloudy"; s.fog = true; }
    else s.kind = cl.sub === "overcast" || cl.cloud >= 0.7 ? "cloudy" : "clear";
    s.costume = s.kind === "rain" ? "rain" : s.kind === "snow" ? "snow" : s.kind === "wind" ? (s.cold ? "snow" : "wind") : (s.kind === "clear" || s.kind === "cloudy") && s.cold ? "snow" : "";
    return s;
  }
  var ACTS = { clear: "playing with a red ball in a flower meadow", cloudy: "playing tug with a rope toy in the garden", rain: "jumping into a puddle together in the rain",
    snow: "rolling a big snowball in the snow", wind: "chasing autumn leaves in the wind", storm: "playing with a ball of yarn on the jetty while the storm rolls over the lake" };
  function noteOf(cl, s) {
    var part = PART[cl.phase] || "";
    if (!cl.known) return "Weather unavailable · " + part;
    var said = { storm: cl.sub === "hail" ? "Hailstorm" : "Thunderstorm", snow: cl.sub === "blizzard" ? "Blizzard" : "Snow", rain: cl.sub === "drizzle" ? "Drizzle" : cl.sub === "heavy" ? "Heavy rain" : "Rain", wind: "Windy", fog: "Fog" }[cl.kind] ||
      (s.kind === "cloudy" ? "Cloudy" : cl.heat ? "Hot and clear" : cl.frost ? "Clear and frosty" : cl.sub === "partly" ? "Partly cloudy" : "Clear skies");
    var deg = cl.temp == null ? "" : " · " + Math.round(UNIT_F ? cl.temp * 9 / 5 + 32 : cl.temp) + (UNIT_F ? "°F" : "°C");
    return said + " near you" + deg + " · " + part;
  }
  var CLOUD = function (y) { return '<path d="M6.6 ' + (16 + y) + 'h10.6a4 4 0 0 0 .5-7.96A5.6 5.6 0 0 0 6.9 9.3a3.4 3.4 0 0 0-.3 6.7z" fill="#dfe5ee" stroke="#8a94a6" stroke-width="1.2" transform="translate(0 ' + y + ')"/>'; };
  function iconOf(s) {
    var night = s.light === "night" || s.light === "late", p;
    if (s.kind === "clear") p = night ? '<path d="M15.2 3.6a8.4 8.4 0 1 0 5.2 13.6A7 7 0 0 1 15.2 3.6z" fill="#e8ecff"/>' : '<circle cx="12" cy="12" r="4.4" fill="#ffd24d"/><path d="M12 2.6v2.3M12 19.1v2.3M2.6 12h2.3M19.1 12h2.3M5.4 5.4l1.6 1.6M17 17l1.6 1.6M5.4 18.6L7 17M17 7l1.6-1.6" stroke="#ffd24d" stroke-width="1.8" stroke-linecap="round"/>';
    else if (s.kind === "cloudy") p = CLOUD(0);
    else if (s.kind === "rain") p = CLOUD(-3) + '<path d="M8.5 17l-1 3M12.5 17l-1 3M16.5 17l-1 3" stroke="#8fc7ff" stroke-width="1.8" stroke-linecap="round"/>';
    else if (s.kind === "snow") p = CLOUD(-3) + '<g fill="#fff"><circle cx="8.5" cy="18.5" r="1.3"/><circle cx="12.5" cy="20" r="1.3"/><circle cx="16.5" cy="18.5" r="1.3"/></g>';
    else if (s.kind === "storm") p = CLOUD(-3) + '<path d="M12.6 14.5l-2.6 4.2h2.6l-1.4 3.8 4-5.2h-2.6l1.4-2.8z" fill="#ffd24d"/>';
    else p = '<path d="M3 9h11.5a2.7 2.7 0 1 0-2.6-3.4M3 13h15.5a2.8 2.8 0 1 1-2.7 3.6M3 17h7" fill="none" stroke="#7fc9a8" stroke-width="1.8" stroke-linecap="round"/>';
    return '<svg viewBox="0 0 24 24">' + p + "</svg>";
  }

  /* ===================================================================== the look: the home page's lake. The sun (a moon at night) rises out of the
     water behind them as the site loads; the weather picks the sky, water and hills (the home hero's weather colours), the time of day
     tints every colour (T), and Sunny and Puppy stand on the jetty. */
  var TIME = {
    morning: { bg: "#fffaf3", bg2: "#fbeee0", tint: "#ffcfa8", k: 0.12, dark: false },
    day:     { bg: "#ffffff", bg2: "#f5f5f3", tint: "#ffffff", k: 0, dark: false },
    eve:     { bg: "#fbf1ee", bg2: "#f1dfe0", tint: "#e79a8c", k: 0.22, dark: false },
    night:   { bg: "#141829", bg2: "#1b2136", tint: "#141829", k: 0.55, dark: true },
    late:    { bg: "#0f1322", bg2: "#161b2e", tint: "#0f1322", k: 0.62, dark: true }
  };
  var DISC = { clear: "#ffd54a", cloudy: "#dfe3ea", rain: "#a9bfdc", snow: "#e6f0fb", wind: "#c7ecd9", storm: "#3a4566" };
  var DC = [820, 560, 200]; /* the sun at the end of its rise: centre and radius (it comes up out of the lake, see rise()) */
  var LT = TIME.day;
  function hx(c) { return [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)]; }
  function mixc(a, b, u) { var x = hx(a), y = hx(b); return "#" + x.map(function (v, i) { var o = Math.round(v + (y[i] - v) * u).toString(16); return o.length < 2 ? "0" + o : o; }).join(""); }
  function T(c) { return mixc(c, LT.tint, LT.k); }

  /* ===================================================================== the drawing kit: the characters' own ink, kept thin and sparing */
  var INK = "#111";
  function ink(w) { return ' stroke="' + INK + '" stroke-width="' + w + '" stroke-linejoin="round" stroke-linecap="round"'; }
  function line(w, c) { return ' fill="none" stroke="' + c + '" stroke-width="' + w + '" stroke-linejoin="round" stroke-linecap="round"'; }
  /* shapes drawn outline first, fill second: one clean outer outline round a cluster of circles */
  function cloud(x, y, k, fill, sw) {
    var cs = [[x, y, 34 * k], [x + 40 * k, y - 18 * k, 44 * k], [x + 84 * k, y, 32 * k]], o = "", f = "";
    cs.forEach(function (c) { if (sw) o += '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="' + c[2] + '" fill="' + INK + '" stroke="' + INK + '" stroke-width="' + sw * 2 + '"/>'; f += '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="' + c[2] + '" fill="' + fill + '"/>'; });
    return o + f;
  }
  function stars(n) { var g = ""; for (var i = 0; i < n; i++) g += '<circle class="w-tw" style="animation-delay:-' + (i % 5) * 0.5 + 's" cx="' + ((i * 211) % 2400 - 400) + '" cy="' + (-200 + (i * 131) % 640) + '" r="' + (2 + i % 3) + '" fill="#fff6d0"/>'; return g; }
  function defs() {
    var k = S ? S.kind : "clear", dark = LT.dark, P = dark ? NIGHT : PAL[k] || PAL.cloudy, c = function (x) { return dark ? x : T(x); };
    if (dark && k === "storm") P = { sky: ["#07090e", "#0d111a", "#161c29"], water: ["#141b29", "#0a0f19"], sun: "#9aa3b8" };
    if (S && S.fog && !dark) P = { sky: ["#f7f6f3", "#eceae5", "#e2e0d9"], water: ["#e4e1da", "#cfcbc0"], sun: "#f0e4bd" };
    return "<defs>" +
      '<linearGradient id="slw-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + c(P.sky[0]) + '"/><stop offset="0.55" stop-color="' + c(P.sky[1]) + '"/><stop offset="1" stop-color="' + c(P.sky[2]) + '"/></linearGradient>' +
      '<linearGradient id="slw-water" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="' + c(P.water[0]) + '"/><stop offset="0.6" stop-color="' + c(P.water[1]) + '"/></linearGradient>' +
      '<radialGradient id="slw-glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="' + c(P.sun) + '" stop-opacity="1"/><stop offset="1" stop-color="' + c(P.sun) + '" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="slw-pool" cx="50%" cy="60%" r="50%"><stop offset="0" stop-color="#5d6ba3" stop-opacity="0.55"/><stop offset="1" stop-color="#5d6ba3" stop-opacity="0"/></radialGradient>' +
      '<radialGradient id="slw-ball" cx="0.35" cy="0.3" r="0.75"><stop offset="0" stop-color="#ff8a7a"/><stop offset="1" stop-color="#e2384a"/></radialGradient>' +
      '<radialGradient id="slw-snowball" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#c9daf0"/></radialGradient>' +
      '<clipPath id="slw-above"><rect x="-700" y="-1100" width="3000" height="' + (1100 + HY) + '"/></clipPath>' +
      "</defs>";
  }

  /* ---- where the two of them stand (world units; the floor line is GY) and the size of each ---- */
  var PX = 620, SX = 1000, PUP = 250, SUN = 340, PFOOT = 0.923, SFOOT = 0.941;

  /* ---- the world: the home page's lake. The sun (a moon at night) rises out of the water as the site loads;
     weather picks the sky, the water and the hills; Sunny and Puppy stand on the jetty. ---- */
  var HY = 640; /* the horizon */
  var PAL = {
    clear:  { sky: ["#fffaf0", "#fff1cf", "#ffe49a"], water: ["#ffd970", "#f0ae2c"], hills: ["#f6e3ad", "#efcf82"], sun: "#ffd54a", glint: "#fff6d6" },
    cloudy: { sky: ["#f8f7f4", "#ecebe6", "#dcdad2"], water: ["#dcd8cc", "#bdb7a6"], hills: ["#e8e4d9", "#d6d0c1"], sun: "#f3e1a2", glint: "#fbfaf6" },
    rain:   { sky: ["#f3f5f8", "#dfe5ed", "#c3cddb"], water: ["#c9d3df", "#9fb0c6"], hills: ["#dfe4ec", "#c8d1de"], sun: "#e7edf6", glint: "#f4f7fb" },
    snow:   { sky: ["#fbfcfe", "#eef3fa", "#dce6f3"], water: ["#e6edf5", "#bccbdd"], hills: ["#f5f8fc", "#e3eaf3"], sun: "#fff2c9", glint: "#ffffff" },
    wind:   { sky: ["#fbfcf9", "#eef4ec", "#d9e8db"], water: ["#d6e6d9", "#a9cbb5"], hills: ["#e6efe3", "#d2e2d3"], sun: "#ffe08a", glint: "#f7fbf6" },
    storm:  { sky: ["#a7b0c2", "#7d879d", "#5f6a82"], water: ["#5f6a82", "#3e475c"], hills: ["#7a8499", "#687288"], sun: "#c9cfdb", glint: "#c9d2e3" }
  };
  var NIGHT = { sky: ["#0b101c", "#111a2d", "#1b2a47"], water: ["#1c2b47", "#0f1830"], hills: ["#18233a", "#131c30"], sun: "#ece6d4", glint: "#9fb4e6" };
  function worldSVG(s) {
    var k = s.kind, dark = LT.dark, P = dark ? NIGHT : PAL[k] || PAL.cloudy, cx = DC[0], r = DC[2], bg = "", i;
    var c = function (x) { return dark ? x : T(x); };
    if (dark && k === "storm") P = { sky: ["#07090e", "#0d111a", "#161c29"], water: ["#141b29", "#0a0f19"], hills: ["#101624", "#0c111c"], sun: "#9aa3b8", glint: "#7f8fb3" };
    if (s.fog && !dark) P = { sky: ["#f7f6f3", "#eceae5", "#e2e0d9"], water: ["#e4e1da", "#cfcbc0"], hills: ["#ecebe6", "#e0ddd5"], sun: "#f0e4bd", glint: "#fbfaf7" };
    var edge = dark ? "#0b111d" : c("#5b4026"), deck = dark ? "#1a2335" : c(k === "snow" ? "#8a6a48" : "#7a5634");
    /* sky */
    bg += '<rect x="-700" y="-1100" width="3000" height="' + (1100 + HY + 4) + '" fill="url(#slw-sky)"/>';
    if (dark && k !== "storm" && k !== "rain") bg += stars(40);
    /* the rising sun (or moon), with its glow, kept above the horizon */
    var glowOp = dark ? 0.16 : k === "clear" ? 0.55 : k === "storm" ? 0.12 : 0.35;
    bg += '<g clip-path="url(#slw-above)"><g class="sl-rise">' +
      '<circle cx="' + cx + '" cy="' + DC[1] + '" r="' + r * 2.1 + '" fill="url(#slw-glow)" opacity="' + glowOp + '"/>' +
      '<circle class="sl-sun-disc" cx="' + cx + '" cy="' + DC[1] + '" r="' + r + '" fill="' + c(P.sun) + '"' + (k === "storm" && !dark ? ' opacity="0.55"' : "") + "/>" +
      (dark && k === "clear" ? '<circle cx="' + (cx - r * 0.3) + '" cy="' + (DC[1] - r * 0.15) + '" r="' + r * 0.12 + '" fill="#d9d2bd" opacity="0.6"/><circle cx="' + (cx + r * 0.25) + '" cy="' + (DC[1] + r * 0.2) + '" r="' + r * 0.08 + '" fill="#d9d2bd" opacity="0.5"/>' : "") +
      "</g></g>";
    /* weather in the sky */
    var cloudFill = dark ? (k === "storm" ? "#1c2232" : "#2a3350") : c(k === "storm" ? "#4d576d" : k === "rain" ? "#b9c5d6" : k === "snow" ? "#e9eef6" : "#f3f2ee");
    if (k === "cloudy" || k === "rain" || k === "storm" || k === "snow" || s.fog) {
      bg += '<g class="w-drift" opacity="0.95">' + cloud(240, 300, 1.7, cloudFill, 0) + cloud(1060, 250, 2.1, cloudFill, 0) + "</g>";
      if (k !== "cloudy" || s.fog) bg += '<g class="w-drift2" opacity="0.9">' + cloud(640, 360, 1.5, cloudFill, 0) + "</g>";
    }
    if (k === "wind") bg += '<g class="w-drift"><path d="M420 330 h300 a42 42 0 1 0 -42 -42 M360 410 h440 a46 46 0 1 1 -46 46 M980 300 h220"' + line(5, dark ? "#7fb7a0" : c("#8ccbb0")) + ' opacity="0.75"/></g>';
    if (k === "storm") bg += '<rect class="w-flash" x="-700" y="-1100" width="3000" height="' + (1100 + HY) + '" fill="#eef2ff" opacity="0"/><path class="w-bolt" d="M1040 250 L1006 340 L1034 340 L996 440 L1076 322 L1044 322 L1074 250Z" fill="#fff8d6" opacity="0"/>';
    /* hills on the horizon */
    bg += '<path d="M-700 ' + (HY - 30) + 'C-200 ' + (HY - 120) + " 200 " + (HY - 90) + " 520 " + (HY - 34) + "C640 " + (HY - 12) + " 720 " + (HY - 18) + " 780 " + (HY - 6) + "L780 " + (HY + 4) + "L-700 " + (HY + 4) + 'Z" fill="' + c(P.hills[0]) + '"/>';
    bg += '<path d="M860 ' + (HY - 6) + "C1000 " + (HY - 50) + " 1180 " + (HY - 96) + " 1380 " + (HY - 66) + "C1600 " + (HY - 40) + " 1900 " + (HY - 70) + " 2300 " + (HY - 50) + "L2300 " + (HY + 4) + "L860 " + (HY + 4) + 'Z" fill="' + c(P.hills[1]) + '"/>';
    /* the water, with glints under the sun */
    bg += '<rect x="-700" y="' + HY + '" width="3000" height="' + (H - HY + 1800) + '" fill="url(#slw-water)"/>';
    var gl = "";
    for (i = 0; i < 26; i++) { var gy = HY + 12 + (i * 37) % 230, gw = 34 + (i * 53) % 130, gx = cx - 300 + (i * 97) % 600; gl += '<rect x="' + gx + '" y="' + gy + '" width="' + gw + '" height="4" rx="2" fill="' + c(P.glint) + '"/>'; }
    bg += '<g class="w-drift2" opacity="' + (dark ? 0.3 : 0.62) + '">' + gl + "</g>";
    /* a small boat far out */
    bg += '<g transform="translate(1210 ' + (HY + 18) + ') scale(1.3)" opacity="' + (dark ? 0.7 : 0.9) + '"><path d="M-26 0h52l-8 9h-36z" fill="' + edge + '"/><path d="M0 -2v-44l22 40z" fill="' + c(dark ? "#2a3350" : "#fffdf6") + '" stroke="' + edge + '" stroke-width="2"/><path d="M-3 -4v-30l-15 28z" fill="' + c(dark ? "#222b44" : "#fff3cf") + '" stroke="' + edge + '" stroke-width="2"/></g>';
    if (dark && k !== "storm") bg += '<ellipse cx="' + cx + '" cy="' + (GY - 120) + '" rx="560" ry="300" fill="url(#slw-pool)"/>'; /* a pool of light, so Puppy never melts into the dark */
    /* the jetty they stand on: deck, a front edge, posts into the water */
    var posts = "";
    for (var px = -380; px <= 1220; px += 160) posts += '<rect x="' + px + '" y="' + (GY + 12) + '" width="16" height="' + (H - GY + 1600) + '" fill="' + edge + '"/>';
    bg += posts + '<rect x="-700" y="' + (GY - 4) + '" width="' + (700 + 1260) + '" height="18" rx="3" fill="' + deck + '"/>' + '<rect x="-700" y="' + (GY + 10) + '" width="' + (700 + 1260) + '" height="6" fill="' + edge + '" opacity="0.6"/>';
    if (k === "snow") bg += '<rect x="-700" y="' + (GY - 8) + '" width="' + (700 + 1258) + '" height="9" rx="4.5" fill="#ffffff"/>';
    if (k === "rain") bg += '<ellipse cx="820" cy="' + (GY + 2) + '" rx="300" ry="9" fill="' + c(dark ? "#2a3556" : "#cfdcf0") + '" opacity="0.9"/>';
    /* reeds at the edges, as on the home page */
    var reeds = "";
    [[1330, 1], [1356, 0.8], [1384, 0.92], [150, 0.9], [176, 0.72]].forEach(function (rd) { var h = 210 * rd[1], x = rd[0]; reeds += '<path d="M' + x + " " + (H + 40) + "Q" + (x + 10) + " " + (H - h / 2) + " " + (x + 4) + " " + (H - h) + '"' + line(5, edge) + '/><rect x="' + (x - 5) + '" y="' + (H - h - 6) + '" width="14" height="40" rx="7" fill="' + edge + '"/>'; });
    return { bg: bg, fg: '<g class="w-drift" style="animation-duration:9s">' + reeds + "</g>" };
  }
  /* ---- the toys ---- */
  function propSVG(kind) {
    if (kind === "ball") return '<svg width="90" height="90" viewBox="-45 -45 90 90"><circle r="34" fill="url(#slw-ball)"' + ink(3) + '/><path d="M-30 -6 Q0 10 30 -8" fill="none" stroke="#fff" stroke-width="3" opacity="0.5"/><ellipse cx="-12" cy="-16" rx="10" ry="6" fill="#fff" opacity="0.75" transform="rotate(-30 -12 -16)"/></svg>';
    if (kind === "yarn") return '<svg width="80" height="80" viewBox="-40 -40 80 80"><g class="sl-spin"><circle r="30" fill="' + T("#6ea8ff") + '"' + ink(3) + '/><path d="M-24 -14 Q0 -30 24 -14 M-28 2 Q0 -14 28 2 M-22 16 Q0 2 22 16 M-8 -28 Q-22 0 -8 28 M10 -28 Q24 0 10 28" fill="none" stroke="#2f6fe0" stroke-width="2.4"/></g><ellipse cx="-10" cy="-14" rx="8" ry="5" fill="#fff" opacity="0.6"/></svg>';
    if (kind === "snowball") return '<svg width="200" height="200" viewBox="-100 -100 200 200"><circle r="80" fill="url(#slw-snowball)"' + ink(3) + '/><g class="sl-spin" opacity="0.5" fill="#b9cde6"><circle cx="-30" cy="-20" r="7"/><circle cx="24" cy="10" r="9"/><circle cx="-10" cy="40" r="6"/><circle cx="40" cy="-34" r="5"/></g><ellipse cx="-30" cy="-40" rx="20" ry="11" fill="#fff" opacity="0.9" transform="rotate(-30 -30 -40)"/></svg>';
    if (kind === "leaf") return '<svg width="60" height="60" viewBox="-30 -30 60 60"><path d="M-22 0 Q0 -18 22 0 Q0 18 -22 0Z" fill="#e8892f"' + ink(2) + '/><path d="M-18 0 H18" stroke="#9c4a1a" stroke-width="1.6"/></svg>';
    if (kind === "rope") return '<svg width="1600" height="900" viewBox="0 0 1600 900" style="overflow:visible"><path class="sl-rope-o" fill="none"' + ink(11) + '/><path class="sl-rope" fill="none" stroke="#e9c98a" stroke-width="7" stroke-linecap="round" stroke-dasharray="7 6"/><circle class="sl-knot1" r="10" fill="#e9c98a"' + ink(2.5) + '/><circle class="sl-knot2" r="10" fill="#e9c98a"' + ink(2.5) + "/></svg>";
    return "";
  }

  /* ---- Sunny's weather clothes: layers added to his own drawing, so the face, colours and shape stay his ---- */
  function costumeSVG(kind) {
    function P(r, a) { a = a * Math.PI / 180; return (110 + r * Math.cos(a)).toFixed(1) + " " + (125 + r * Math.sin(a)).toFixed(1); }
    function hood(color, trim) { return '<path d="M' + P(77, -197) + " A77 77 0 1 1 " + P(77, 17) + " L" + P(64, 17) + " A64 64 0 1 0 " + P(64, -197) + ' Z" fill="' + color + '" stroke="#111" stroke-width="2.5" stroke-linejoin="round"/>' + (trim ? '<path d="M' + P(66, -190) + " A66 66 0 1 1 " + P(66, 10) + '" fill="none" stroke="' + trim + '" stroke-width="2" opacity="0.8"/>' : ""); }
    function hem(y, color) { var a = Math.asin((y - 125) / 66) * 180 / Math.PI; return '<path d="M' + P(66.5, a) + " A66.5 66.5 0 0 1 " + P(66.5, 180 - a) + ' Z" fill="' + color + '" stroke="#111" stroke-width="2.5" stroke-linejoin="round"/>'; }
    if (kind === "rain") return hood("#4d8dff", "#9cc2ff") + hem(156, "#4d8dff") + '<path d="M110 156 V190" stroke="#111" stroke-width="2"/><circle cx="102" cy="166" r="2.6" fill="#ffd54a" stroke="#111" stroke-width="1.4"/><circle cx="102" cy="178" r="2.6" fill="#ffd54a" stroke="#111" stroke-width="1.4"/>';
    if (kind === "snow") return '<path d="M' + P(68, -150) + " A68 68 0 0 1 " + P(68, -30) + ' Z" fill="#4d8dff" stroke="#111" stroke-width="2.5" stroke-linejoin="round"/><path d="M' + P(67, -151) + " L" + P(67, -29) + '" stroke="#2f6fe0" stroke-width="8" stroke-linecap="round"/><path d="M' + P(67, -151) + " L" + P(67, -29) + '" stroke="#111" stroke-width="1.4" opacity="0.5"/>' +
      hem(158, "#de364d") + '<path d="M60 170 Q110 182 160 170 M66 182 Q110 192 154 182" fill="none" stroke="#9e1f33" stroke-width="1.8" opacity="0.7"/>' +
      '<path d="M56 150 Q110 166 164 150 L166 160 Q110 178 54 160 Z" fill="#f4efe6" stroke="#111" stroke-width="2.2" stroke-linejoin="round"/><path d="M74 157 l0 7 M90 161 l0 7 M106 163 l0 7 M122 162 l0 7 M138 159 l0 7 M152 155 l0 7" stroke="#de364d" stroke-width="3"/><path d="M140 160 q6 18 -2 30 l10 2 q8 -14 2 -32 z" fill="#f4efe6" stroke="#111" stroke-width="2" stroke-linejoin="round"/>';
    if (kind === "wind") return hem(154, "#2bb59a") + '<path d="M110 154 V190" stroke="#111" stroke-width="2"/><path d="M' + P(66, 26) + ' l12 -10 l-4 14 z" fill="#2bb59a" stroke="#111" stroke-width="2" stroke-linejoin="round"/><path d="M' + P(66, 154) + ' l-12 -10 l4 14 z" fill="#2bb59a" stroke="#111" stroke-width="2" stroke-linejoin="round"/>';
    return "";
  }
  var SCARF = '<svg class="sl-scarf" viewBox="0 0 220 220" style="position:absolute;inset:0;width:100%;height:100%;overflow:visible" aria-hidden="true"><path d="M84 116Q128 133 178 117L180 127Q128 144 82 126Z" fill="#de364d" stroke="#111" stroke-width="2.2" stroke-linejoin="round"/><path d="M146 128q6 16 -1 30l11 2q6 -16 -1 -31z" fill="#de364d" stroke="#111" stroke-width="2.2" stroke-linejoin="round"/><circle cx="150" cy="130" r="5.5" fill="#c92a42" stroke="#111" stroke-width="2"/></svg>';
  var uid = 0;
  function uniq(svg) { var p = "sl" + (++uid) + "-"; return svg.replace(/id="([\w-]+)"/g, 'id="' + p + '$1"').replace(/url\(#([\w-]+)\)/g, "url(#" + p + "$1)").replace(/href="#([\w-]+)"/g, 'href="#' + p + '$1"'); }

  /* ---- the characters: the site's own drawings; puppy.js is fetched if this page has not loaded it yet ---- */
  function needPuppy() {
    if (win.Puppy || doc.querySelector("script[data-puppy]")) return;
    var sc = doc.createElement("script");
    sc.src = /sunny-story\.js/.test(SELF) ? SELF.replace(/sunny-story\.js/, "puppy.js") : "puppy.js";
    sc.async = true; sc.setAttribute("data-puppy", "");
    (doc.head || html).appendChild(sc);
  }
  function stylesheetOk() { var l = doc.querySelector('link[href*="sunny.css"]'); return !!l && l.media !== "print" && !!l.sheet; }
  function charsReady() {
    if (!(win.Sunny && typeof win.Sunny.art === "function")) return false;
    needPuppy();
    return !!(win.Puppy && typeof win.Puppy.art === "function") && stylesheetOk();
  }

  /* ===================================================================== building the scene */
  var S = null, CL = null, A = null, built = false, cam = { s: 1, tx: 0, ty: 0 }, vw = 0, vh = 0;
  function makeActor(cls, size, inner, over) {
    var a = doc.createElement("div"); a.className = "sl-actor " + cls; a.style.width = size + "px"; a.style.height = size + "px";
    a.innerHTML = '<div class="sl-pose">' + inner + (over || "") + "</div>";
    return { el: a, pose: a.querySelector(".sl-pose"), size: size };
  }
  function shadowEl() { var e = doc.createElement("div"); e.className = "sl-shadow"; return e; }
  function propEl(kind, w, h) { var e = doc.createElement("div"); e.className = "sl-prop"; e.style.width = w + "px"; e.style.height = h + "px"; e.style.margin = (-h / 2) + "px 0 0 " + (-w / 2) + "px"; e.innerHTML = propSVG(kind); return e; }
  function build(withChars) {
    built = true;
    LT = TIME[S.light] || TIME.day;
    R.world.style.setProperty("--charB", LT.dark ? "0.97" : "1");
    tone(LT);
    var w = worldSVG(S), svgOpen = '<svg width="1600" height="900" viewBox="0 0 1600 900" aria-hidden="true">';
    R.cam.innerHTML = svgOpen + defs() + w.bg + '</svg><div class="sl-actors" style="position:absolute;inset:0"></div>' + svgOpen + w.fg + "</svg>";
    var actors = R.cam.querySelector(".sl-actors");
    A = { props: {} };
    if (S.kind === "clear") { A.props.ball = propEl("ball", 90, 90); }
    if (S.kind === "storm") { A.props.ball = propEl("yarn", 80, 80); }
    if (S.kind === "snow") { A.props.snow = propEl("snowball", 200, 200); }
    if (S.kind === "wind") { A.props.leaf1 = propEl("leaf", 60, 60); A.props.leaf2 = propEl("leaf", 60, 60); }
    if (S.kind === "cloudy") { A.props.rope = doc.createElement("div"); A.props.rope.className = "sl-prop"; A.props.rope.innerHTML = propSVG("rope"); }
    A.pShadow = shadowEl(); A.sShadow = shadowEl(); actors.appendChild(A.pShadow); actors.appendChild(A.sShadow);
    if (A.props.snow) { A.props.snowShadow = shadowEl(); actors.appendChild(A.props.snowShadow); actors.appendChild(A.props.snow); }
    if (A.props.ball) { A.props.ballShadow = shadowEl(); actors.appendChild(A.props.ballShadow); }
    if (withChars) {
      A.pup = makeActor("sl-pup", PUP, '<div class="puppy is-in" data-emotion="happy"><div class="puppy__char">' + uniq(win.Puppy.art()) + "</div></div>", S.costume === "snow" ? SCARF : "");
      A.sun = makeActor("sl-sun", SUN, '<div class="sunny is-in" data-emotion="happy"><div class="sunny__char">' + uniq(win.Sunny.art()) + "</div></div>");
      actors.appendChild(A.pup.el); actors.appendChild(A.sun.el);
      A.pupRoot = A.pup.el.querySelector(".puppy"); A.sunRoot = A.sun.el.querySelector(".sunny");
      retail(A.pupRoot); lids(A.pupRoot); if (!reduced) A.flex = flexBody(A.pupRoot);
      if (S.costume === "snow") A.pupRoot.classList.add("sl-scarfed");
      dress(A.sunRoot, S.costume);
      if (S.kind === "snow") A.sunRoot.classList.add("sl-push");
      if (S.kind === "wind") { A.sunRoot.classList.add("sl-reach"); A.sunRoot.classList.add("sl-gust"); }
      if (S.kind === "cloudy") A.sunRoot.classList.add("sl-hold");
      A.pupRoot.setAttribute("data-emotion", S.kind === "storm" ? "happy" : "excited");
    }
    ["ball", "rope", "leaf1", "leaf2"].forEach(function (n) { if (A.props[n]) actors.appendChild(A.props[n]); });
    if (S.kind === "storm") { A.flash = R.cam.querySelector(".w-flash"); A.bolt = R.cam.querySelector(".w-bolt"); }
    layout();
    A.rise = R.cam.querySelector(".sl-rise"); risen = reduced ? shown : Math.min(shown, 0.04); rise(clock);
    animate(reduced ? 0.6 : 0);
    R.world.classList.add("is-on");
    if (!reduced) { R.cam.classList.add("is-push"); seed(); raf = requestAnimationFrame(frame); }
  }
  function tone(t) {
    var k = S ? S.kind : "clear", P = t.dark ? NIGHT : PAL[k] || PAL.cloudy;
    root.style.setProperty("--slBg", t.dark ? P.water[1] : T(P.water[1])); root.classList.toggle("is-light", !t.dark);
  }
  /* Puppy's tail, re-cut for this size. On the site the tail piece also holds his hip, so a swing slides a turned copy of the hip
     (and its pale shading) over the real one. Here only the plume swings (cut just outside the hip's ink line, with a margin that
     tucks under it), and it swings BEHIND a still body that keeps the hip and its outline. The tail keeps its exact shape and its
     own wag (it keeps the class p-tail, so sunny.css drives it with the same pivot); the site's own pieces are hidden. */
  /* both cuts follow the art itself (measured from its pixels): from the top they run down the open gap between the tail and his
     back, so the tail's own outline swings with it; from where they meet (y 800) they hug the left side of the ink line between
     tail and hip, so that line stays on the still hip and covers the joint. PLUME adds a margin that stays inside the gap above
     and tucks under the hip below. */
  var PLUME_CUT = "M-30 560 200 598 216 656 264 650 279 670 266 690 292 700 299 710 306 720 318 730 336 740 336 750 332 760 328 770 328 780 323 790 323 798 306 812 304 820 301 828 295 836 289 844 283 852 280 860 274 868 271 876 268 884 265 892 265 900 262 908 262 916 259 924 259 932 253 940 259 956 259 972 259 996 259 1004 250 1012 246 1044 200 1042 120 1040 -30 1040 Z";
  var PLUME = "M-30 560 200 598 216 656 300 650 320 670 305 690 310 700 320 710 330 720 345 730 360 740 360 750 355 760 345 770 335 780 330 790 330 800 336 812 334 828 325 844 313 860 301 876 295 892 292 908 289 924 283 940 289 972 289 1004 280 1012 270 1044 200 1042 120 1040 -30 1040 Z";
  function retail(pr) {
    var NS = "http://www.w3.org/2000/svg", fit = pr.querySelector(".p-fit"), part = fit && fit.querySelector("use"); if (!part) return;
    var href = part.getAttribute("href"), n = ++uid, first = null;
    ["p-root", "p-base", "p-tail"].forEach(function (c) { var e = fit.querySelector(":scope > g." + c); if (e) { if (!first) first = e; e.style.display = "none"; } });
    var g = doc.createElementNS(NS, "g");
    g.innerHTML = '<defs><clipPath id="sl-plume-' + n + '" clipPathUnits="userSpaceOnUse"><path d="' + PLUME + '"/></clipPath>' +
      '<clipPath id="sl-body-' + n + '" clipPathUnits="userSpaceOnUse"><path clip-rule="evenodd" d="M-40 -40 H1120 V1230 H-40 Z ' + PLUME_CUT + '"/></clipPath></defs>' +
      '<g class="p-tail"><g clip-path="url(#sl-plume-' + n + ')"><use href="' + href + '"/></g></g>' +
      '<g clip-path="url(#sl-body-' + n + ')"><use href="' + href + '"/></g>';
    fit.insertBefore(g, first || fit.firstChild);
  }
  /* Puppy's eyes at this size. His blink squashes only the iris and his happy face only half-covers the eye, so the big dark eye
     shape shows through as two black discs. Here a lid in his own fur colour (#38363C, sampled from the art) covers each socket
     exactly (the outlines were measured from the art, every 10 degrees) when he blinks or smiles; a soft line closes the blink. */
  var LIDS = '<g class="sl-lids"><path d="M722 565 722 583 717 600 707 616 697 629 684 641 668 649 653 656 636 658 620 658 604 656 589 651 574 645 559 638 546 627 534 614 526 599 523 582 522 565 525 548 531 533 538 518 547 504 558 491 572 481 586 471 602 466 620 460 638 462 656 466 672 475 687 485 698 499 707 514 714 531 718 548Z"/><path d="M969 480 970 491 970 504 967 516 964 529 956 541 946 552 935 564 921 570 905 571 889 569 876 561 863 553 852 544 844 531 838 518 834 506 827 494 828 480 830 467 832 453 836 440 842 427 850 414 861 404 874 395 889 391 905 392 920 397 932 405 942 415 951 425 957 436 962 447 965 458 967 469Z"/></g>' +
    '<g class="sl-lash" fill="none" stroke="#100B0E" stroke-width="24" stroke-linecap="round"><path d="M538 588 Q620 628 704 588"/><path d="M842 500 Q905 534 970 500"/></g>';
  function lids(pr) {
    var at = pr.querySelector(".p-lids"); if (!at) return;
    var g = doc.createElementNS("http://www.w3.org/2000/svg", "g"); g.setAttribute("class", "sl-eyes"); g.innerHTML = LIDS;
    at.parentNode.insertBefore(g, at); /* above the eyes, under the site's own smile lines */
  }
  /* Puppy's legs and body, flexible like a dog's. The art is one flat drawing whose legs run into the body with no line between, so
     they are not cut out (that is what made seams); the drawing is bent instead, with two SVG displacement maps: one swings the
     legs in diagonal pairs (near hind + far front against far hind + near front, a trot), weighted from the top of the leg (0) to
     the paw (1); one lifts and drops the middle of the back. Smooth maps, so nothing tears; animate() sets how much, each frame. */
  var FLEXMAPS = null;
  function flexMaps() {
    if (FLEXMAPS) return FLEXMAPS;
    function gs(x, c, w) { var d = (x - c) / w; return Math.exp(-d * d); }
    function ss(a, b, x) { var u = Math.max(0, Math.min(1, (x - a) / (b - a))); return u * u * (3 - 2 * u); }
    /* each map covers the filter's whole area (-20..240): outside a map an SVG displacement reads "empty" as a big fixed shift and
       copies bits of the drawing into the air (a floating sliver of ear above his head) */
    function map(fn) {
      var N = 260, c = doc.createElement("canvas"); c.width = c.height = N; var x = c.getContext("2d"); if (!x) return null;
      var im = x.createImageData(N, N);
      for (var j = 0; j < N; j++) for (var i = 0; i < N; i++) { var v = fn(i - 20 + 0.5, j - 20 + 0.5), k = (j * N + i) * 4; im.data[k] = 128 + Math.round(127 * Math.max(-1, Math.min(1, v[0]))); im.data[k + 1] = 128 + Math.round(127 * Math.max(-1, Math.min(1, v[1]))); im.data[k + 2] = 128; im.data[k + 3] = 255; }
      x.putImageData(im, 0, 0); return c.toDataURL();
    }
    /* leg centres in the drawing's 220 box, measured from the art: near hind 72, far hind 98, near front 119, far front 149 */
    var swing = map(function (x, y) { return [(gs(x, 72.5, 13) - gs(x, 97.6, 6) - gs(x, 119, 12) + gs(x, 149, 12)) * ss(160, 196, y), 0]; });
    var spine = map(function (x, y) { return [0, gs(x, 110, 38) * gs(y, 125, 30)]; });
    /* the head (above the neck, clear of the tail tip that curls up by his back), turning round the neck at (135, 122) */
    function head(x, y) { var d = (x - 58) / 20, e = (y - 108) / 20; return (1 - ss(100, 128, y)) * ss(36, 56, x) * (1 - Math.exp(-d * d - e * e)); }
    var tilt = map(function (x, y) { var w = head(x, y); return [-(y - 122) / 110 * w, (x - 135) / 110 * w]; });
    var nod = map(function (x, y) { return [0, head(x, y)]; });
    /* the ear tips, measured from the art: left (74, 19), right (168, 10); they flick in and down, or perk out and up */
    var ears = map(function (x, y) { var l = gs(x, 74, 16) * gs(y, 22, 18), r = gs(x, 168, 16) * gs(y, 14, 18); return [r - l, -0.5 * (l + r)]; });
    FLEXMAPS = swing && spine && tilt && nod && ears ? { swing: swing, spine: spine, tilt: tilt, nod: nod, ears: ears } : false;
    return FLEXMAPS;
  }
  function flexBody(pr) {
    var m = flexMaps(); if (!m) return null;
    var NS = "http://www.w3.org/2000/svg", svg = pr.querySelector(".puppy__svg"), art = svg && svg.querySelector(".p-art"); if (!art) return null;
    var id = "sl-flex-" + (++uid), f = doc.createElementNS(NS, "filter");
    [["id", id], ["filterUnits", "userSpaceOnUse"], ["primitiveUnits", "userSpaceOnUse"], ["x", "-20"], ["y", "-20"], ["width", "260"], ["height", "260"], ["color-interpolation-filters", "sRGB"]].forEach(function (a) { f.setAttribute(a[0], a[1]); });
    var img = function (h, r) { return '<feImage href="' + h + '" x="-20" y="-20" width="260" height="260" preserveAspectRatio="none" result="' + r + '"/>'; };
    var dmap = function (i, m, r) { return '<feDisplacementMap in="' + i + '" in2="' + m + '" scale="0" xChannelSelector="R" yChannelSelector="G"' + (r ? ' result="' + r + '"' : "") + "/>"; };
    f.innerHTML = img(m.swing, "m1") + img(m.spine, "m2") + img(m.tilt, "m3") + img(m.nod, "m4") + img(m.ears, "m5") +
      dmap("SourceGraphic", "m1", "a") + dmap("a", "m2", "b") + dmap("b", "m3", "c") + dmap("c", "m4", "d") + dmap("d", "m5");
    (svg.querySelector("defs") || svg.insertBefore(doc.createElementNS(NS, "defs"), svg.firstChild)).appendChild(f);
    art.setAttribute("filter", "url(#" + id + ")");
    var dm = f.querySelectorAll("feDisplacementMap");
    return { el: [dm[0], dm[1], dm[2], dm[3], dm[4]], v: [0, 0, 0, 0, 0], eyes: pr.querySelector(".p-eyes"), tongue: pr.querySelector(".p-tongue") };
  }
  /* legs, spine, head tilt (23 = about 6 degrees), head nod, ears; each only written when it really changes */
  function setFlex(legs, spine, tilt, nod, ears) {
    var F = A && A.flex; if (!F) return;
    [legs, spine, tilt || 0, nod || 0, ears || 0].forEach(function (v, i) { if (Math.abs(v - F.v[i]) > 0.05) { F.v[i] = v; F.el[i].setAttribute("scale", v.toFixed(2)); } });
  }
  /* the level in the disc eases up toward the real progress; a soft wave rides on top, calm at the start and once it is full */
  var risen = 0;
  function rise(t) {
    if (!A || !A.rise) return;
    var u = Math.min(1, Math.max(0, risen)), e = 1 - Math.pow(1 - u, 2); /* eases out as it nears the top */
    A.rise.setAttribute("transform", "translate(0 " + ((1 - e) * (DC[2] + HY - DC[1] + 40)).toFixed(1) + ")");
  }
  function dress(rootEl, kind) {
    if (!kind) return;
    var svg = rootEl.querySelector(".sunny__svg"), body = svg && svg.querySelector(".s-body"), sprout = body && body.querySelector(".s-sprout");
    if (!body) return;
    var g = doc.createElementNS("http://www.w3.org/2000/svg", "g"); g.setAttribute("class", "sl-cos");
    g.innerHTML = costumeSVG(kind);
    body.insertBefore(g, sprout || null); /* under the sprout, so it still pokes out of the hood */
    rootEl.classList.add("sl-cos-on"); rootEl.classList.add("sl-cos-" + kind);
  }
  function choose() {
    CL = climateOf(WX.rec, phaseNow()); S = sceneOf(CL);
    R.icon.innerHTML = iconOf(S); R.note.textContent = noteOf(CL, S);
    var said = "Sunny and Puppy " + ACTS[S.kind] + ", " + { morning: "in the morning", day: "in the afternoon", eve: "in the evening", night: "at night", late: "at night" }[S.light] + ".";
    R.world.setAttribute("aria-label", said);
    R.live.textContent = said + " " + R.note.textContent + ".";
  }

  /* ---- the camera: fills the screen; on a tall or narrow screen it keeps both of them, large, in view ---- */
  var FOCUS = [490, 1140];
  function layout() {
    vw = win.innerWidth || html.clientWidth; vh = win.innerHeight || html.clientHeight;
    var s = Math.min(Math.max(vw / W, vh / H), vw / (FOCUS[1] - FOCUS[0] + 40));
    cam.s = s; cam.tx = vw / 2 - (FOCUS[0] + FOCUS[1]) / 2 * s; cam.ty = vh * (vw < vh ? 0.47 : 0.55) - 610 * s;
    R.world.style.transform = "translate(" + cam.tx.toFixed(1) + "px," + cam.ty.toFixed(1) + "px) scale(" + s.toFixed(4) + ")";
    sizeCanvas();
  }
  function wx2(x) { return cam.tx + x * cam.s; } function wy2(y) { return cam.ty + y * cam.s; }

  /* ===================================================================== the play: a few coordinated moves, all loops, nothing random */
  function hopY(u, h) { return u <= 0 || u >= 1 ? 0 : -h * Math.sin(Math.PI * u); }
  function squash(u) { return u > 1 && u < 1.25 ? Math.sin((u - 1) / 0.25 * Math.PI) : 0; } /* the landing, after a hop */
  function setActor(a, x, foot, dy, rot, sx, sy) {
    a.el.style.transform = "translate(" + (x - a.size / 2).toFixed(1) + "px," + (GY - a.size * foot).toFixed(1) + "px)";
    a.pose.style.transform = "translateY(" + dy.toFixed(1) + "px) rotate(" + (rot || 0).toFixed(2) + "deg) scale(" + (sx || 1).toFixed(3) + "," + (sy || 1).toFixed(3) + ")";
  }
  function shadow(el, x, lift, w) { var k = Math.max(0.5, 1 - lift / 180); el.style.transform = "translate(" + x.toFixed(1) + "px," + (GY - 2) + "px) scale(" + (w / 100 * k).toFixed(3) + "," + (k).toFixed(3) + ")"; el.style.opacity = (0.4 + 0.6 * k).toFixed(2); }
  function place(el, x, y, rot) { el.style.transform = "translate(" + x.toFixed(1) + "px," + y.toFixed(1) + "px)" + (rot != null ? " rotate(" + rot.toFixed(1) + "deg)" : ""); }
  var lastLand = { p: -1, s: -1 }, nextLaugh = 4, boltAt = 3 + 2.5, boltT = -1, blinkAt = 2.5;
  /* Puppy's brain: what he looks at, how his head and ears answer it, and the little things a real puppy does unasked.
     Every value eases toward its target (so nothing snaps), and the moments come at uneven times (so nothing loops). */
  var PB = { t: -1, ex: 0, ey: 0, nod: 0, tilt: 0, ears: 0, tiltTo: 0, tiltUntil: 0, nextTilt: 3.5, earT: -9, earK: 0, nextEar: 2, wasUp: false };
  function rand(a, b) { return a + Math.random() * (b - a); }
  function brain(t, target, airborne, landing, excited) {
    var dt = PB.t < 0 ? 0 : Math.min(0.1, t - PB.t); PB.t = t;
    var hx = PX + 0.08 * PUP + (A.pupX || 0), hy = GY - PUP * PFOOT + 0.34 * PUP + (A.pupY || 0);
    var dx = target[0] - hx, dy = target[1] - hy, k = 1 - Math.exp(-dt * 7);
    /* eyes lead, the head follows a little later, as real eyes do */
    PB.ex += (Math.max(-1, Math.min(1, dx / 220)) * 14 - PB.ex) * Math.min(1, k * 1.8);
    PB.ey += (Math.max(-1, Math.min(1, dy / 220)) * 10 - PB.ey) * Math.min(1, k * 1.8);
    PB.nod += (Math.max(-1, Math.min(1, -dy / 260)) * 7 - PB.nod) * k;
    /* a curious tilt now and then, held, then let go */
    if (t > PB.nextTilt) { PB.tiltTo = (Math.random() < 0.5 ? -1 : 1) * rand(14, 22); PB.tiltUntil = t + rand(0.9, 1.6); PB.nextTilt = t + rand(4.5, 8.5); }
    var tiltGoal = t < PB.tiltUntil ? PB.tiltTo : Math.max(-6, Math.min(6, dx / 60));
    PB.tilt += (tiltGoal - PB.tilt) * (1 - Math.exp(-dt * 5));
    /* ears: a twitch at odd moments, a flop that follows through after landing, perked while he is in the air */
    if (t > PB.nextEar) { PB.earT = t; PB.earK = rand(-9, 9); PB.nextEar = t + rand(2.2, 5.5); }
    if (landing && PB.wasUp) { PB.earT = t; PB.earK = 14; }
    PB.wasUp = airborne;
    var since = t - PB.earT, flick = since < 0.9 ? PB.earK * Math.exp(-since * 5) * Math.cos(since * 22) : 0;
    var earGoal = (airborne ? -6 : 0) + flick;
    PB.ears += (earGoal - PB.ears) * Math.min(1, (1 - Math.exp(-dt * 18)));
    var F = A.flex;
    if (F && F.eyes) F.eyes.setAttribute("transform", "translate(" + PB.ex.toFixed(1) + " " + PB.ey.toFixed(1) + ")");
    if (F && F.tongue) { F.tongue.style.transformBox = "fill-box"; F.tongue.style.transformOrigin = "50% 0%"; F.tongue.style.transform = excited ? "scaleY(" + (1 + 0.14 * Math.sin(t * 15)).toFixed(3) + ")" : ""; } /* panting */
    return [PB.tilt, PB.nod, PB.ears];
  }
  function animate(t) {
    if (!A) return;
    var k = S.kind, pdx = 0, pdy = 0, prot = 0, psx = 1, psy = 1, sdx = 0, sdy = 0, srot = 0, ssx = 1, ssy = 1, u, ph;
    var breathe = Math.sin(t * 2.1) * 0.012, legs = 0, spine = 2 * Math.sin(t * 2.1); /* Puppy's legs and back (see flexBody) */
    var gaze = [SX, GY - SUN * 0.6], air = false, land = false; /* what Puppy watches (see brain) */
    if (k === "clear") {
      /* the ball bounces between them; Puppy pounces when it comes his way, Sunny bumps it back */
      var Pd = 1.25; ph = (t % (2 * Pd)) / Pd; var toSun = ph < 1, f = toSun ? ph : ph - 1;
      var bx = toSun ? 770 + (860 - 770) * f : 860 - (860 - 770) * f, by = GY - 34 + hopY(f, 150);
      place(A.props.ball, bx, by, bx * 2.2); shadow(A.props.ballShadow, bx, GY - 34 - by, 70);
      u = ((t + Pd * 0.15) % (2 * Pd)) / (Pd * 0.55); pdy = hopY(u, 34); if (squash(u)) { psy = 1 - 0.05 * squash(u); psx = 1 + 0.04 * squash(u); }
      prot = 3 * Math.sin(Math.PI * Math.min(1, Math.max(0, u)));
      if (u > 0 && u < 1) { legs = 13 * Math.sin(2 * Math.PI * u); spine = -6 * Math.sin(Math.PI * u); } /* legs paddle and the back stretches in the pounce */
      else if (u >= 1 && u < 1.25) spine = 7 * Math.sin((u - 1) / 0.25 * Math.PI); /* and gives on landing */
      u = ((t + Pd * 1.15) % (2 * Pd)) / (Pd * 0.5); sdy = hopY(u, 18);
      gaze = [bx, by]; air = u > 0 && u < 1; land = squash(u) > 0;
      var pre = u < 0 ? u : u - 2 / 0.55; if (pre > -0.45 && pre < 0) { psy *= 1 - 0.07 * Math.sin(-pre / 0.45 * Math.PI); prot += 1.6 * Math.sin(t * 38) * Math.sin(-pre / 0.45 * Math.PI); } /* crouch and wiggle before the pounce */
    } else if (k === "cloudy") {
      /* tug of war: they lean back in turn and the rope goes with them */
      var pull = Math.sin(t * 2.3), d = 9 * pull;
      pdx = d; sdx = d; prot = -2.5 - 2 * pull; srot = 2.5 - 2 * pull;
      legs = 7 * pull; spine = 3 + 3 * pull; /* legs braced, digging in as he pulls */
      gaze = [SX, GY - SUN * 0.62];
      var p0 = [PX - PUP / 2 + 0.745 * PUP + d, GY - PUP * PFOOT + 0.53 * PUP], p1 = [SX - SUN / 2 + 0.2 * SUN + d, GY - SUN * SFOOT + 0.6 * SUN];
      var mx = (p0[0] + p1[0]) / 2, my = (p0[1] + p1[1]) / 2 + 12 + 4 * Math.cos(t * 4.6), path = "M" + p0[0].toFixed(1) + " " + p0[1].toFixed(1) + " Q" + mx.toFixed(1) + " " + my.toFixed(1) + " " + p1[0].toFixed(1) + " " + p1[1].toFixed(1);
      var rp = A.props.rope; rp.querySelector(".sl-rope").setAttribute("d", path); rp.querySelector(".sl-rope-o").setAttribute("d", path);
      rp.querySelector(".sl-knot1").setAttribute("cx", p0[0] + 8); rp.querySelector(".sl-knot1").setAttribute("cy", p0[1] + 2);
      rp.querySelector(".sl-knot2").setAttribute("cx", p1[0] - 8); rp.querySelector(".sl-knot2").setAttribute("cy", p1[1] + 2);
    } else if (k === "rain") {
      /* together, into the puddle: up, splash, up again */
      var Pr = 1.7;
      u = (t % Pr) / (Pr * 0.42); sdy = hopY(u, 58); if (squash(u)) { ssy = 1 - 0.06 * squash(u); ssx = 1 + 0.05 * squash(u); }
      var u2 = ((t - 0.12 + Pr) % Pr) / (Pr * 0.42); pdy = hopY(u2, 70); if (squash(u2)) { psy = 1 - 0.07 * squash(u2); psx = 1 + 0.05 * squash(u2); }
      if (u2 > 0 && u2 < 1) { legs = 12 * Math.sin(2 * Math.PI * u2); spine = -7 * Math.sin(Math.PI * u2); } else if (squash(u2)) spine = 8 * squash(u2);
      gaze = u2 > 0 && u2 < 1 ? [SX, GY - SUN * 0.75 + sdy] : [SX - 60, GY]; air = u2 > 0 && u2 < 1; land = squash(u2) > 0; /* at Sunny in the air, at the splash after */
      if (u2 > 1.6 && u2 < 2.38) psy *= 1 - 0.06 * Math.sin((u2 - 1.6) / 0.78 * Math.PI); /* gathering for the next jump */
      var n = Math.floor(t / Pr); if (u >= 1 && lastLand.s !== n) { lastLand.s = n; splashAt(SX, GY + 4, 1); } if (u2 >= 1 && lastLand.p !== n) { lastLand.p = n; splashAt(PX + 10, GY + 4, 0.9); }
    } else if (k === "snow") {
      /* Sunny rolls the big snowball; Puppy bounds about beside it */
      srot = -5 + Math.sin(t * 3) * 1.2; sdx = Math.sin(t * 1.5) * 6;
      place(A.props.snow, 812 + sdx, GY - 80, (t * 40) % 360 * 0 + sdx * 0.8); A.props.snow.querySelector(".sl-spin").style.transform = "rotate(" + (-t * 30 % 360).toFixed(1) + "deg)";
      shadow(A.props.snowShadow, 812 + sdx, 0, 170);
      var Ps = 0.9; u = (t % Ps) / (Ps * 0.7); pdy = hopY(u, 30); pdx = -40 + 40 * Math.sin(t * Math.PI / (Ps * 2)); prot = 4 * Math.cos(t * Math.PI / (Ps * 2));
      legs = 12 * Math.sin(t * 2 * Math.PI / (Ps * 0.5)); spine = 5 * Math.sin(t * 4 * Math.PI / (Ps * 0.5)); /* bounding: a quick trot, the back rippling */
      gaze = Math.sin(t * 0.7) > 0 ? [812, GY - 80] : [SX, GY - SUN * 0.62]; air = u > 0 && u < 1; land = squash(u) > 0;
      var ns = Math.floor(t / Ps); if (u >= 1 && lastLand.p !== ns) { lastLand.p = ns; prints.push({ x: PX + pdx - 20, y: GY + 6, a: 1 }, { x: PX + pdx + 24, y: GY + 10, a: 1 }); if (prints.length > 24) prints.splice(0, 2); }
    } else if (k === "wind") {
      /* the leaves: one dances round Sunny's raised hand, the other teases Puppy, who jumps for it */
      var hx = SX - SUN / 2 + 0.83 * SUN, hy = GY - SUN * SFOOT + 0.2 * SUN;
      place(A.props.leaf1, hx + 40 * Math.cos(t * 1.7), hy - 30 + 24 * Math.sin(t * 3.4), 30 * Math.sin(t * 2.4));
      var Pw = 2.2; u = (t % Pw) / (Pw * 0.38); pdy = hopY(u, 64); if (squash(u)) { psy = 1 - 0.06 * squash(u); }
      if (u > 0 && u < 1) { legs = 14 * Math.sin(2 * Math.PI * u); spine = -7 * Math.sin(Math.PI * u); } else if (squash(u)) spine = 8 * squash(u); /* reaching for the leaf */
      place(A.props.leaf2, PX + 30 + 30 * Math.sin(t * 1.1), GY - PUP - 40 + 22 * Math.sin(t * 2.2) + Math.min(0, pdy * 0.3), 40 * Math.sin(t * 1.9));
      sdy = Math.sin(t * 2.6) * 4; srot = Math.sin(t * 1.3) * 2;
      gaze = [PX + 30 + 30 * Math.sin(t * 1.1), GY - PUP - 40 + 22 * Math.sin(t * 2.2)]; air = u > 0 && u < 1; land = squash(u) > 0;
      if (u > 2.2 && u < 2.63) psy *= 1 - 0.07 * Math.sin((u - 2.2) / 0.43 * Math.PI); /* crouch, eyes on the leaf */
    } else if (k === "storm") {
      /* by the window: Sunny rolls the yarn, Puppy paws it back */
      var yx = 808 + 46 * Math.sin(t * 1.5);
      place(A.props.ball, yx, GY - 26, null); A.props.ball.querySelector(".sl-spin").style.transform = "rotate(" + ((yx - 808) * 2).toFixed(1) + "deg)";
      ssy = 0.95; ssx = 1.04; sdy = 8; srot = Math.sin(t * 1.5) * 2;
      var near = Math.max(0, -Math.sin(t * 1.5)); prot = 5 * near; pdx = 14 * near; pdy = -8 * Math.max(0, Math.sin(t * 3 + 1)) * near;
      legs = -9 * near * Math.sin(t * 6); spine = 2 + 4 * near; /* pawing at the yarn */
      gaze = [yx, GY - 26];
    }
    if (A.pup) {
      A.pupX = pdx; A.pupY = pdy;
      var hd = A.flex ? brain(t, gaze, air, land, S.kind !== "storm") : [0, 0, 0];
      setActor(A.pup, PX + pdx, PFOOT, pdy, prot, psx, psy * (1 + breathe)); shadow(A.pShadow, PX + pdx + 8, -pdy, 170); setFlex(legs, spine, hd[0], hd[1], hd[2]);
    }
    if (A.sun) { setActor(A.sun, SX + sdx, SFOOT, sdy, srot, ssx, ssy * (1 - breathe * 0.6)); shadow(A.sShadow, SX + sdx, -sdy, 150); }
    /* now and then Sunny laughs, and Puppy blinks */
    if (A.sunRoot && t > nextLaugh) { nextLaugh = t + 6 + (t * 7 % 3); PB.tiltTo = -18; PB.tiltUntil = t + 1.3; A.sunRoot.setAttribute("data-emotion", "laugh"); setTimeout(function () { if (A && A.sunRoot) A.sunRoot.setAttribute("data-emotion", "happy"); }, 1600); }
    if (A.pupRoot && t > blinkAt) { blinkAt = t + 2.6 + (t * 13 % 2); A.pupRoot.classList.add("is-blink"); setTimeout(function () { if (A && A.pupRoot) A.pupRoot.classList.remove("is-blink"); }, 120); }
    /* lightning, far away and soft: a flicker in the window; Puppy's ears perk, nothing more */
    if (A.flash) {
      if (t > boltAt && boltT < 0) boltT = 0;
      if (boltT >= 0) {
        boltT += 1 / 60; var b = boltT < 0.09 ? 0.75 : boltT < 0.17 ? 0.1 : boltT < 0.3 ? 0.5 : Math.max(0, 0.5 - (boltT - 0.3) * 1.1);
        A.flash.style.opacity = (b * 0.8).toFixed(3); A.bolt.style.opacity = (b > 0.3 ? 1 : 0).toString();
        if (A.pupRoot) A.pupRoot.classList.toggle("is-perk", boltT < 1.2);
        if (boltT > 1.3) { boltT = -1; boltAt = t + 8 + (t * 3 % 5); A.flash.style.opacity = "0"; A.bolt.style.opacity = "0"; }
      }
    }
  }

  /* ===================================================================== the weather, drawn: rain, splashes, ripples, snow, prints, leaves */
  var cv = R.fx, g = cv.getContext ? cv.getContext("2d") : null, DPR = Math.min(1.5, win.devicePixelRatio || 1);
  var drops = [], flakes = [], leaves = [], rings = [], drips = [], prints = [], raf = 0, lastT = 0, clock = 0, ringAcc = 0;
  function sizeCanvas() { if (!g) return; cv.width = Math.round(vw * DPR); cv.height = Math.round(vh * DPR); g.setTransform(DPR, 0, 0, DPR, 0, 0); }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function areaK() { return Math.max(0.45, Math.min(1.2, (vw * vh) / (1440 * 900))); }
  var LEAF_C = ["#e8892f", "#d9622b", "#f0b13c", "#c94a2a"], PETAL_C = ["#ffffff", "#ffd9e4", "#fff3b8"];
  function newDrop(any) { var near = Math.random() < 0.35; return { x: rnd(-0.1, 1.1) * vw, y: any ? rnd(0, vh) : rnd(-0.3, 0) * vh, v: near ? rnd(1100, 1400) : rnd(750, 950), len: near ? rnd(20, 28) : rnd(11, 16), a: near ? 0.55 : 0.32, w: near ? 2.2 : 1.5 }; }
  function newFlake(any) { var near = Math.random() < 0.3; return { x: rnd(-0.05, 1.05) * vw, y: any ? rnd(0, vh) : rnd(-0.1, 0) * vh, r: near ? rnd(3.2, 4.8) : rnd(1.4, 2.6), v: near ? rnd(55, 85) : rnd(28, 50), ph: rnd(0, 6.3), a: near ? 0.95 : 0.7 }; }
  function newLeaf(any, petal) { var dir = S.wx > 0.1 ? 1 : -1; return { x: any ? rnd(0, vw) : dir > 0 ? rnd(-0.25, -0.02) * vw : rnd(1.02, 1.25) * vw, y: rnd(0.05, 0.8) * vh, vx: dir * rnd(110, 220) * (0.5 + S.wind), vy: rnd(-10, 30), rot: rnd(0, 6.3), vr: rnd(-3, 3), s: (petal ? rnd(5, 7) : rnd(10, 15)) * Math.max(0.6, cam.s), ph: rnd(0, 6.3), c: (petal ? PETAL_C : LEAF_C)[(Math.random() * (petal ? 3 : 4)) | 0], petal: petal }; }
  function seed() {
    if (!g) return;
    var k = areaK(), i, n;
    drops = []; flakes = []; leaves = []; rings = []; drips = [];
    if (S.rain) { n = Math.round((S.kind === "storm" ? 60 : 45 + 60 * Math.min(1.5, S.rain)) * k); for (i = 0; i < n; i++) drops.push(newDrop(true)); }
    if (S.snow) { n = Math.round((40 + 50 * Math.min(1.6, S.snow)) * k); for (i = 0; i < n; i++) flakes.push(newFlake(true)); }
    var windy = S.kind === "wind" ? 14 : (S.kind === "clear" || S.kind === "cloudy") && S.wind > 0.55 ? 5 : 0; /* wind as a layer on calmer scenes */
    for (i = 0; i < Math.round(windy * Math.max(0.6, k)); i++) leaves.push(newLeaf(true, S.kind !== "wind"));
  }
  function splashAt(x, y, k) {
    if (!g || reduced) return;
    for (var i = 0; i < 9; i++) { var a = -Math.PI * (0.12 + 0.76 * i / 8); drips.push({ x: wx2(x + rnd(-30, 30)), y: wy2(y), vx: Math.cos(a) * rnd(120, 260) * cam.s * k, vy: Math.sin(a) * rnd(220, 380) * cam.s * k, t: 0 }); }
    rings.push({ x: wx2(x), y: wy2(y + 6), t: 0, m: 0.9, big: 1 });
  }
  function frame(now) {
    if (done) return;
    raf = requestAnimationFrame(frame);
    if (doc.hidden) { lastT = 0; return; }
    var dt = lastT ? Math.min(0.05, (now - lastT) / 1000) : 0; lastT = now; clock += dt;
    animate(clock);
    risen += (shown - risen) * Math.min(1, dt * 4.5); rise(clock); /* the sun rises at the pace the site really loads */
    if (!g) return;
    g.clearRect(0, 0, vw, vh);
    var slant = (S.wx > 0.1 ? 1 : -1) * Math.min(0.5, 0.08 + S.wind * 0.4), i, p, s = cam.s;
    if (drops.length) {
      var clip = false; /* the lake: the storm falls everywhere */
      if (clip) { g.save(); g.beginPath(); g.arc(wx2(DC[0]), wy2(DC[1]), DC[2] * s, 0, Math.PI * 2); g.clip(); } /* the storm stays inside the disc */
      g.strokeStyle = LT.dark ? "#8fa4d6" : "#8fb0dc"; g.lineCap = "round";
      for (i = 0; i < drops.length; i++) {
        p = drops[i]; p.y += p.v * dt; p.x += p.v * slant * dt;
        if (p.y - p.len > vh || p.x < -0.15 * vw || p.x > 1.15 * vw) { drops[i] = newDrop(false); continue; }
        g.globalAlpha = p.a; g.lineWidth = p.w; g.beginPath(); g.moveTo(p.x, p.y); g.lineTo(p.x - p.len * slant, p.y - p.len); g.stroke();
      }
      if (clip) g.restore();
      if (S.kind === "rain") { /* rain rings on the puddle */
        ringAcc += dt * (3 + 4 * S.rain);
        while (ringAcc > 1) { ringAcc -= 1; rings.push({ x: wx2(rnd(560, 1080)), y: wy2(GY + rnd(4, 18)), t: 0, m: rnd(0.7, 1.1) }); }
      }
    }
    if (rings.length) {
      g.strokeStyle = "#ffffff"; g.lineWidth = 1.6;
      for (i = rings.length - 1; i >= 0; i--) {
        var r = rings[i]; r.t += dt / r.m; if (r.t >= 1) { rings.splice(i, 1); continue; }
        var rad = (r.big ? 10 + r.t * 70 : 4 + r.t * 22) * s; g.globalAlpha = 0.6 * (1 - r.t);
        g.beginPath(); g.ellipse(r.x, r.y, rad, rad * 0.25, 0, 0, Math.PI * 2); g.stroke();
      }
    }
    if (drips.length) {
      for (i = drips.length - 1; i >= 0; i--) {
        p = drips[i]; p.t += dt; p.vy += 900 * s * dt; p.x += p.vx * dt; p.y += p.vy * dt; if (p.t > 0.7) { drips.splice(i, 1); continue; }
        g.globalAlpha = 1; g.fillStyle = "#cfe3ff"; g.strokeStyle = INK; g.lineWidth = 1.4;
        g.beginPath(); g.arc(p.x, p.y, 4.2 * s, 0, Math.PI * 2); g.fill(); g.stroke();
      }
    }
    if (prints.length) {
      g.fillStyle = "#9fb6d8";
      for (i = prints.length - 1; i >= 0; i--) { p = prints[i]; p.a -= dt * 0.18; if (p.a <= 0) { prints.splice(i, 1); continue; } g.globalAlpha = 0.6 * p.a; g.beginPath(); g.ellipse(wx2(p.x), wy2(p.y), 9 * s, 4 * s, 0, 0, Math.PI * 2); g.fill(); }
    }
    if (flakes.length) {
      g.fillStyle = "#fff"; g.strokeStyle = LT.dark ? "rgba(0,0,0,0)" : "#c9d8ea"; g.lineWidth = 1; var sway = S.wx > 0.1 ? 1 : -1;
      for (i = 0; i < flakes.length; i++) {
        p = flakes[i]; p.ph += dt * 1.3; p.y += p.v * dt; p.x += (Math.sin(p.ph) * 14 + sway * S.wind * 60) * dt * (p.r / 2.5);
        if (p.y > vh + 6 || p.x < -0.08 * vw || p.x > 1.08 * vw) { flakes[i] = newFlake(false); continue; }
        g.globalAlpha = p.a; g.beginPath(); g.arc(p.x, p.y, p.r, 0, Math.PI * 2); g.fill(); g.stroke();
      }
    }
    g.lineWidth = 1.6; g.strokeStyle = INK;
    for (i = 0; i < leaves.length; i++) {
      p = leaves[i]; p.ph += dt * 2; p.x += p.vx * dt; p.y += (p.vy + Math.sin(p.ph) * 40) * dt; p.rot += p.vr * dt;
      if (p.x < -0.3 * vw || p.x > 1.3 * vw || p.y > vh + 20) { leaves[i] = newLeaf(false, p.petal); continue; }
      g.save(); g.translate(p.x, p.y); g.rotate(p.rot); g.scale(1, 0.55 + 0.45 * Math.abs(Math.sin(p.ph * 0.7))); g.globalAlpha = 1; g.fillStyle = p.c;
      g.beginPath(); g.moveTo(-p.s, 0); g.quadraticCurveTo(0, -p.s * 0.8, p.s, 0); g.quadraticCurveTo(0, p.s * 0.8, -p.s, 0); g.fill(); g.stroke(); g.restore();
    }
    g.globalAlpha = 1;
  }

  /* ===================================================================== the real progress: the page, the weather, the characters */
  var P = { dom: 0, res: 0, wx: 0, art: 0 }, WT = { dom: 1, res: 4, wx: 1, art: 2 }, shown = 0, lastPct = -1, done = false, artErr = null, endTimer = 0;
  function resFrac() {
    if (doc.readyState === "complete") return 1;
    var n = 0, d = 0;
    Array.prototype.forEach.call(doc.images, function (im) { if (root.contains(im) || im.loading === "lazy") return; n++; if (im.complete) d++; });
    Array.prototype.forEach.call(doc.querySelectorAll('link[rel="stylesheet"]'), function (l) { if (l.media === "print") return; n++; if (l.sheet) d++; });
    if (doc.fonts) { n++; if (doc.fonts.status === "loaded") d++; }
    return n ? Math.min(0.95, d / n) : 0; /* the rest is the window's own load event */
  }
  function tick() {
    if (done) return;
    if (!S && WX.done) choose();
    if (S && !built) {
      if (charsReady()) { P.art = 1; try { build(true); } catch (e) { artErr = String(e && e.message || e); built = true; P.art = 1; } }
      else if (Date.now() - T0 > 6000) { P.art = 1; artErr = "the characters did not arrive"; try { build(false); } catch (e2) { built = true; } } /* the world alone, never an empty screen */
    }
    P.dom = doc.readyState === "loading" ? 0 : 1; P.res = resFrac(); P.wx = WX.done ? 1 : 0;
    var sum = 0, tot = 0; for (var k in P) { sum += P[k] * WT[k]; tot += WT[k]; }
    shown = Math.max(shown, Math.min(sum / tot, (Date.now() - T0) / SHOW_MS)); /* paced to SHOW_MS, capped by the real loading */
    var pct = Math.round(shown * 100);
    if (pct !== lastPct) { lastPct = pct; if (reduced) { risen = shown; rise(0); } R.pct.textContent = pct + "%"; R.bar.setAttribute("aria-valuenow", String(pct)); }
    var all = P.dom && P.res === 1 && P.wx && P.art && Date.now() - T0 >= SHOW_MS;
    if (all && !endTimer) { R.label.textContent = hold ? "Loaded (held for checking)" : "Ready"; if (!hold) endTimer = setTimeout(function () { finish(false); }, reduced ? 200 : 650); } /* time for the sun to finish rising */
    if (!hold && Date.now() - T0 > MAX_MS) finish(false); /* a slow resource never holds the site back */
  }
  var timer = setInterval(tick, 100); tick();
  /* into the site with Sunny: he leaves the scene and flies, in an arc, to his real place on the page (the hero perch or his
     corner, wherever sunny.js has put him), shedding his weather clothes on the way; Puppy trots off; the scene fades behind them.
     When he lands, the flying Sunny steps aside for the real one, at the same size in the same spot. */
  var flying = false;
  function handover() {
    var Sn = win.Sunny, real = Sn && Sn.el, tgt = real && real.querySelector(".sunny__svg");
    if (reduced || !A || !A.sun || !A.sunRoot || !tgt) return false;
    var tr = tgt.getBoundingClientRect(), src = A.sunRoot.querySelector(".sunny__svg"), sr = src && src.getBoundingClientRect();
    if (!sr || !tr.width || !sr.width || !win.Element.prototype.animate) return false;
    cancelAnimationFrame(raf);
    flying = true; real.style.visibility = "hidden";
    var fly = doc.createElement("div"); fly.className = "sl-actor sl-fly";
    fly.style.cssText = "position:fixed;left:" + sr.left + "px;top:" + sr.top + "px;width:" + sr.width + "px;height:" + sr.height + "px;z-index:2147483001;pointer-events:none;transform-origin:0 0;will-change:transform";
    fly.appendChild(A.sunRoot); doc.body.appendChild(fly);
    var dx = tr.left - sr.left, dy = tr.top - sr.top, k = tr.width / sr.width, ms = 1150;
    fly.animate([{ transform: "none" }, { transform: "translate(" + (dx * 0.45).toFixed(1) + "px," + (dy * 0.45 - 90).toFixed(1) + "px) scale(" + ((1 + k) / 2).toFixed(3) + ")", offset: 0.5 },
      { transform: "translate(" + dx.toFixed(1) + "px," + dy.toFixed(1) + "px) scale(" + k.toFixed(3) + ")" }], { duration: ms, easing: "cubic-bezier(0.45, 0, 0.25, 1)", fill: "forwards" });
    var cos = fly.querySelector(".sl-cos"); if (cos) cos.animate([{ opacity: 1 }, { opacity: 0 }], { duration: ms * 0.7, delay: ms * 0.2, fill: "forwards" });
    A.sunRoot.setAttribute("data-emotion", "excited");
    if (A.pup) { var t0 = A.pup.el.style.transform; A.pup.el.animate([{ transform: t0 }, { transform: t0 + " translateX(-60px) translateY(-14px)", offset: 0.25 }, { transform: t0 + " translateX(-520px)" }], { duration: 900, easing: "cubic-bezier(0.55, 0, 0.75, 0.4)", fill: "forwards" }); }
    setTimeout(function () { real.style.visibility = ""; if (fly.parentNode) fly.parentNode.removeChild(fly); flying = false; if (style.parentNode && !root.parentNode) style.parentNode.removeChild(style); }, ms + 30);
    return true;
  }
  /* into the site, "Into the sun" (_models-enter.html, 06): the camera flies into the disc. The whole film zooms 5x toward the
     sun's centre and fades (1 s, ease-in), Sunny and Puppy still in it; 350 ms in, the page settles in from a slight zoom
     (0.9 s, ease-out) and the companions on the page fade in with it. Measured against the mockup in .reanimate/into-the-sun. */
  var INTO_MS = 1000, SITE_DELAY = 350, SITE_MS = 900, EASE_IN = "cubic-bezier(0.64, 0, 0.78, 0)", EASE_OUT = "cubic-bezier(0.22, 1, 0.36, 1)";
  function intoSun() {
    if (reduced || !win.Element.prototype.animate) return false;
    var disc = R.world && R.world.querySelector(".sl-sun-disc"), b = disc && disc.getBoundingClientRect();
    var ox = b && b.width ? b.left + b.width / 2 : wx2(DC[0]), oy = b && b.width ? b.top + b.height / 2 : wy2(DC[1]);
    cancelAnimationFrame(raf);
    root.style.transition = "none"; root.style.pointerEvents = "none";
    root.style.transformOrigin = ox.toFixed(1) + "px " + oy.toFixed(1) + "px";
    root.animate([{ transform: "none", opacity: 1 }, { transform: "scale(5)", opacity: 0 }], { duration: INTO_MS, easing: EASE_IN, fill: "forwards" });
    function settle(el, kf) {
      var a = el.animate(kf, { duration: SITE_MS, delay: SITE_DELAY, easing: EASE_OUT, fill: "both" });
      a.onfinish = function () { a.cancel(); el.style.removeProperty("visibility"); }; /* hand the element back to its own styles */
    }
    var site = doc.getElementById("hey") || doc.getElementById("top") || doc.querySelector("main"); /* Portfolio Motion edit: #top */
    if (site) settle(site, [{ transform: "scale(1.06)", opacity: 0 }, { transform: "none", opacity: 1 }]);
    Array.prototype.forEach.call(doc.querySelectorAll("body > .sunny, body > .puppy"), function (c) {
      c.style.setProperty("visibility", "visible", "important"); /* the film hides them while it plays */
      settle(c, [{ opacity: 0 }, { opacity: 1 }]);
    });
    return true;
  }
  function finish(skipped) {
    if (done) return; done = true; clearInterval(timer); clearTimeout(endTimer);
    sess("sunny:loader", "1");
    var into = intoSun();
    if (!into) { handover(); root.classList.add("is-out"); }
    setTimeout(function () {
      cancelAnimationFrame(raf);
      html.classList.remove("sl-on");
      if (root.parentNode) root.parentNode.removeChild(root);
      if (style.parentNode && !flying) style.parentNode.removeChild(style); /* the flying Sunny still needs it */
      win.removeEventListener("keydown", onKey); win.removeEventListener("resize", onResize);
      A = null;
      if (pref("puppy:met") !== "1") { store("puppy:met", "1"); afterStory(); }
    }, into ? INTO_MS + 30 : 950);
  }
  function onKey(e) { if (e.key === "Escape") { e.preventDefault(); finish(true); } }
  var rsz = 0; function onResize() { clearTimeout(rsz); rsz = setTimeout(function () { layout(); if (built && !reduced) seed(); }, 120); }
  R.skip.addEventListener("click", function () { finish(true); });
  win.addEventListener("keydown", onKey); win.addEventListener("resize", onResize);
  layout();

  /* for checking, in the console */
  win.SunnyStory = {
    state: function () { return { scene: S && S.kind, light: S && S.light, phase: S && S.phase, costume: S && S.costume, fog: S && S.fog, rain: S && +S.rain.toFixed(2), snow: S && +S.snow.toFixed(2), wind: S && +S.wind.toFixed(2), camera: cam, characters: !!(A && A.sun), progress: Math.round(shown * 100), tasks: { page: P.dom, resources: +P.res.toFixed(2), weather: P.wx, characters: P.art }, error: artErr, note: R.note.textContent, done: done }; },
    weather: function () { var c = CL; return { source: WX.src, location: WX.loc, error: WX.err, ageMinutes: WX.fetchedAt ? +((Date.now() - WX.fetchedAt) / 60000).toFixed(1) : null, reading: WX.rec,
      climate: c && { kind: c.kind, sub: c.sub, phase: c.phase, dark: c.dark, heat: c.heat, cold: c.cold, frost: !!c.frost, clearing: !!c.clearing, cloud: +c.cloud.toFixed(2), wind: +c.wind.toFixed(2), blowsRight: c.wx > 0.1, temp: c.temp } }; },
    at: function (t) { clock = t; animate(t); } /* a moment of the play, for stills */
  };

  /* ===================================================================== afterwards, on the first visit only: both in the corner, then Puppy goes home */
  var HOME_LINE = "I'm heading home. Need me? You can turn me on anytime from Accessibility settings.";
  function afterStory() {
    var tries = 0, t = setInterval(function () {
      var Sn = win.Sunny;
      if (!(Sn && Sn.el && Sn.setMode)) { if (++tries > 60) clearInterval(t); return; }
      clearInterval(t);
      if (Sn.mode() !== "sunny") return; /* the visitor already keeps Puppy around */
      Sn.setMode("together", { temp: true });
      setTimeout(function () {
        if (!(win.Puppy && win.Puppy.goHome) || Sn.mode() !== "together") return;
        win.Puppy.goHome(HOME_LINE, function () { if (Sn.mode() === "together" && pref("pref:companion") !== "together") Sn.setMode("sunny", { temp: true }); });
        setTimeout(function () { if (Sn.say) Sn.say("See you later, buddy.", 2600); }, 7000);
      }, 10000);
    }, 200);
  }
})();
