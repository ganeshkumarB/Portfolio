/* Copied from the live site (extras.js, the hero perch) by tools/perchx.py. Edits: the scene id (heroLake), where puppy.js lives, and a late pup still takes its spot. */
/* Hero scene: Sunny and Puppy on their spot under the headline (today: the end of the jetty in the Lakeside scene).
   The scene holds a stand-in of each (the mascots' own drawings). The live companion takes its stand-in's place:
   Sunny, or Puppy when the visitor chose Puppy alone; in Together both stand on it, Sunny on its spot and Puppy on its own beside it.
   It flies to its corner once the page is scrolled, and back when the page returns to the top.
   A scene that naps (no data-nap="off") also puts the companion to sleep until the visitor comes close, clicks, types or scrolls. */
(function () {
  "use strict";
  var scene = document.getElementById("heroLake"), slotSun = document.getElementById("heroSun"), slotPup = document.getElementById("heroPup");
  if (!scene || !slotSun || !slotPup) return;
  var SELF = (document.currentScript && document.currentScript.src) || "extras.js";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches || document.documentElement.classList.contains("reduce-motion");
  var A = null, B = null, mode = "dock", raf = 0, napped = false, uid = 0; /* A: the companion on its spot; B: Puppy beside Sunny, in Together */

  /* ---- the stand-ins ---- */
  function uniq(svg) { var p = "hn" + (++uid) + "-"; return svg.replace(/id="([\w-]+)"/g, 'id="' + p + '$1"').replace(/url\(#([\w-]+)\)/g, "url(#" + p + "$1)").replace(/href="#([\w-]+)"/g, 'href="#' + p + '$1"'); }
  function needPuppy() {
    if (window.Puppy || document.querySelector("script[data-puppy]")) return;
    var sc = document.createElement("script");
    sc.src = "/assets/sunny/puppy.js";
    sc.async = true; sc.setAttribute("data-puppy", "");
    document.head.appendChild(sc);
  }
  /* a scene may opt out of the nap (data-nap="off"): its stand-ins are awake and the live companion is not put to sleep */
  var NAPS = scene.getAttribute("data-nap") !== "off", POSE = NAPS ? ' data-act="sleep"' : "";
  var SPOT = scene.getAttribute("data-spot") || "grass"; /* what the companion lands on, for its landing line */
  function draw() {
    var S = window.Sunny, P = window.Puppy, done = true;
    if (!slotSun.firstChild) {
      if (S && typeof S.art === "function") slotSun.innerHTML = '<div class="sunny is-in hero__nap"' + POSE + '><div class="sunny__char">' + uniq(S.art()) + "</div></div>";
      else done = false;
    }
    if (!slotPup.firstChild) {
      if (P && typeof P.art === "function") slotPup.innerHTML = '<div class="puppy is-in hero__nap"' + POSE + '><div class="puppy__char">' + uniq(P.art()) + "</div></div>";
      else { done = false; if (S) needPuppy(); }
    }
    return done;
  }
  var drawTries = 0;
  (function waitArt() { if (draw()) return; if (++drawTries < 100) setTimeout(waitArt, 150); })();

  /* ---- the live companion ---- */
  function companion() { return window.Sunny && window.Sunny.mode ? window.Sunny.mode() : "sunny"; }
  function away() { return document.body.classList.contains("recruiter"); } /* recruiter view hides the companions: the scene keeps its stand-ins */
  function pick() {
    if (away()) return null;
    if (companion() === "puppy") {
      var p = document.querySelector("body > .puppy");
      if (!p || p.classList.contains("is-off")) return null;
      return { root: p, chr: p.querySelector(".puppy__char"), kind: "puppy", perch: "puppy--perch", landing: "puppy--landing", slot: slotPup };
    }
    var s = document.querySelector("body > .sunny");
    if (!s || !s.querySelector(".sunny__char")) return null;
    return { root: s, chr: s.querySelector(".sunny__char"), kind: "sunny", perch: "sunny--perch", landing: "sunny--landing", slot: slotSun };
  }
  function sunnyRoot() { return document.querySelector("body > .sunny"); }
  function pickPup() { /* Together: the real pup takes its own stand-in's place beside Sunny */
    if (away() || companion() !== "together") return null;
    var p = document.querySelector("body > .puppy");
    if (!p || p.classList.contains("is-off") || !p.querySelector(".puppy__char")) return null;
    return { root: p, chr: p.querySelector(".puppy__char"), kind: "puppy", perch: "puppy--perch", landing: "puppy--landing", slot: slotPup, second: true };
  }
  function all() { return A ? (B ? [A, B] : [A]) : []; }
  /* which stand-ins step aside: the one the live companion replaces, and the pup's when the real pup is on the page */
  function mark() {
    var s = sunnyRoot(), c = companion();
    if (s) s.classList.toggle("is-pup-perched", !!A && A.kind === "puppy" && mode === "hero");
    scene.classList.toggle("live-sun", !!A && A.kind === "sunny");
    scene.classList.toggle("live-pup", !!A && (A.kind === "puppy" || c === "together"));
    scene.classList.toggle("is-home", !!A && mode === "hero"); /* the live companion is on its spot right now */
  }
  /* the spot is free when the page is at its top and the spot itself is on screen (the scene's last few pixels may sit below the fold) */
  function fits() { var r = (A ? A.slot : scene).getBoundingClientRect(); return r.top > 80 && r.bottom <= window.innerHeight + 4; }
  function zoom() { return parseFloat(getComputedStyle(document.body).zoom) || 1; } /* edit: page scale */
  function placeOne(e) {
    var r = e.slot.getBoundingClientRect(), root = e.root, z = zoom();
    root.style.left = Math.round((r.right + window.scrollX) / z - root.offsetWidth) + "px";
    root.style.top = Math.round((r.bottom + window.scrollY) / z - root.offsetHeight) + "px";
    root.style.right = "auto"; root.style.bottom = "auto";
  }
  function place() { if (!A || mode !== "hero") return; all().forEach(placeOne); }
  function clearPos(root) { root.style.left = root.style.top = root.style.right = root.style.bottom = ""; }
  /* let go of the current companion without a flight (the visitor switched companions) */
  function releaseOne(e) {
    if (e.flight) { try { e.flight.cancel(); } catch (x) { /* ignore */ } e.flight = null; }
    e.root.classList.remove(e.perch, e.landing, "is-flying");
    if (e.kind === "sunny") e.root.classList.remove("is-flip");
    else if (mode === "hero") e.root.classList.add("is-flip");
    clearPos(e.root);
  }
  function release() {
    if (!A) return;
    all().forEach(releaseOne);
    A = null; B = null; mode = "dock"; mark();
  }
  function setMode(next) {
    if (!A || next === mode) return;
    var list = all(), froms = list.map(function (e) { return e.chr.getBoundingClientRect(); });
    mode = next; mark();
    list.forEach(function (e, i) { fly(e, next, froms[i], i); });
  }
  function fly(E, next, from, order) {
    var root = E.root, chr = E.chr, kind = E.kind, lead = order === 0; /* the first one talks; the second follows a beat later */
    root.classList.add(E.landing);
    if (next === "hero") { root.classList.add(E.perch); placeOne(E); }
    else { root.classList.remove(E.perch); clearPos(root); }
    if (kind === "puppy" && next === "hero") root.classList.remove("is-flip"); /* on the grass the pup faces Sunny */
    var to = chr.getBoundingClientRect();
    /* Portfolio Motion edit: no flight across the content and no landing line: a short fade between the jetty and the dock */
    root.classList.remove(E.landing); if (kind === "puppy" && next === "dock") root.classList.add("is-flip");
    if (!reduced && chr.animate) chr.animate([{ opacity: 0, transform: "scale(0.9)" }, { opacity: 1, transform: "none" }], { duration: 260, easing: "ease-out" });
    if (window.Sunny && window.Sunny.dock) window.Sunny.dock();
    return;
    var dx = (from.left - to.left) / zoom(), dy = (from.top - to.top) / zoom(); /* edit: page scale */
    /* Superman: crouch, launch, a curved flight facing the direction of travel, level off, touch down, dust */
    var S = window.Sunny, P = window.Puppy, going = next === "dock", left = dx > 0; /* dx is old minus new: positive means we travel left */
    root.classList.add("is-flying"); root.classList.toggle("is-flip", left);
    if (S && lead) { S.emote("cool", 2200); if (S.sounds && S.sounds.indexOf("swoosh") > -1) S.sfx("swoosh"); }
    var land = function () {
      E.flight = null;
      root.classList.remove(E.landing, "is-flying");
      if (kind === "puppy") root.classList.toggle("is-flip", going); /* in the corner the pup faces the page; on the grass it faces Sunny */
      else root.classList.remove("is-flip");
      dust();
      if (kind === "puppy" && P && P.pant) P.pant(2400);
      if (S && lead && !(S.quiet && S.quiet()) && !(S.sense && S.sense().talking)) { /* and never over a line already showing */ /* Portfolio Motion edit: silent until the work has been seen */
        if (S.sounds && S.sounds.indexOf("land") > -1) S.sfx("land");
        if (going) { S.emote("proud", 1800); S.say(kind === "puppy" ? "Up, up and… paws down." : "Up, up and… down here.", 2600); }
        else { S.emote("relaxed", 1800); S.say("Back on the " + SPOT + (kind === "puppy" ? "." : B ? ", both of us." : ". Comfy."), 2000); }
      }
    };
    function dust() {
      var d = document.createElement("span"); d.className = "sunny__dust"; d.innerHTML = "<i></i><i></i><i></i><i></i>";
      chr.appendChild(d); setTimeout(function () { if (d.parentNode) d.parentNode.removeChild(d); }, 700);
    }
    /* the path: start at the old spot (dx, dy away from the new one), rise, cruise, settle at 0,0 */
    var sx = dx, sy = dy, lift = going ? 260 : 200;
    var p0 = [sx, sy], p1 = [sx + (0 - sx) * 0.12, sy - lift], p2 = [(0 - sx) * -0.3, -lift * 0.75], p3 = [0, 0];
    function bez(t, a, b2, c, d) { var m = 1 - t; return m * m * m * a + 3 * m * m * t * b2 + 3 * m * t * t * c + t * t * t * d; }
    function lerp(a, b2, t) { return a + (b2 - a) * t; }
    /* Sunny tips into a horizontal cruise; the pup flies nose first, body level, so its lean is smaller */
    var back = kind === "puppy" ? -10 : -22, cruise = kind === "puppy" ? 22 : 78, settle = kind === "puppy" ? 6 : 14;
    function pose(t) { /* lean back on take-off, tip into the cruise, level off for landing */
      var dir = left ? -1 : 1; /* face the way we go */
      var r = t < 0.14 ? lerp(0, back, t / 0.14) : t < 0.55 ? lerp(back, cruise, (t - 0.14) / 0.41) : t < 0.88 ? lerp(cruise, settle, (t - 0.55) / 0.33) : lerp(settle, 0, (t - 0.88) / 0.12);
      return r * dir;
    }
    var frames = [{ transform: "translate(" + sx + "px," + sy + "px) scale(1.06, 0.92)", offset: 0 }];
    var N = 36;
    for (var i = 1; i <= N; i++) {
      var t = i / N, x = bez(t, p0[0], p1[0], p2[0], p3[0]), y = bez(t, p0[1], p1[1], p2[1], p3[1]);
      var sc = 1 + Math.sin(t * Math.PI) * 0.1;
      frames.push({ transform: "translate(" + x.toFixed(1) + "px," + y.toFixed(1) + "px) rotate(" + pose(t).toFixed(1) + "deg) scale(" + sc.toFixed(3) + ")", offset: 0.06 + t * 0.86 });
    }
    frames.push({ transform: "translateY(7px) scale(1.1, 0.88)", offset: 0.95 }, { transform: "translateY(-3px) scale(0.98, 1.03)", offset: 0.985 }, { transform: "none", offset: 1 });
    try {
      E.flight = chr.animate(frames, { duration: going ? 1700 : 1500, delay: lead ? 0 : 140, easing: "cubic-bezier(0.42, 0.02, 0.2, 1)", fill: lead ? "auto" : "backwards" });
      E.flight.onfinish = land;
    } catch (e) { land(); }
  }
  function tick() {
    raf = 0;
    if (away()) { release(); return; }
    if (!A) { if (!attach()) return; }
    else if (!B && companion() === "together") attachPup(); /* edit: the late pup (puppy.js loads after Sunny) still takes its spot */
    var y = window.scrollY || 0;
    if (mode === "hero" && (y > 140 || !fits())) setMode("dock");
    else if (mode === "dock" && y < 40 && fits()) setMode("hero");
    place();
  }
  function schedule() { if (!raf) raf = setTimeout(tick, 16); }
  /* the first nap: once, as the page opens. After that the companion sleeps on its own clock like anywhere else. */
  function nap() {
    if (!NAPS || napped || reduced || !A || mode !== "hero") return;
    var S = window.Sunny;
    if (S && S.nap && S.nap()) napped = true;
  }
  /* start (or restart, after a companion switch) on the page as it is: no flight, just be where we belong */
  function seat(e) { e.root.classList.add(e.perch); placeOne(e); if (e.kind === "puppy") e.root.classList.remove("is-flip"); }
  function attachPup() { /* Together: seat the pup once it is on the page (puppy.js loads on demand) */
    if (!A || A.kind !== "sunny") { B = null; return true; }
    if (companion() !== "together") { if (B) { releaseOne(B); B = null; } return true; }
    if (B) return true;
    var p = pickPup(); if (!p) return false;
    B = p; if (mode === "hero") seat(B); mark();
    return true;
  }
  function attach() {
    var n = pick();
    if (!n) { mark(); return false; }
    if (A && A.root === n.root) { attachPup(); return true; }
    release(); A = n; mode = "dock";
    if ((window.scrollY || 0) < 40 && fits()) {
      seat(A); mode = "hero";
      nap();
    }
    attachPup();
    mark();
    return true;
  }
  function retry(n) { if (attach() && attachPup()) return; if (n > 0) setTimeout(function () { retry(n - 1); }, 150); }
  var hooked = false;
  function hook() {
    if (!attach()) return false;
    if (hooked) return true;
    hooked = true;
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule);
    window.addEventListener("load", schedule); /* fonts and images settle the layout: sit on the final spot */
    scene.addEventListener("transitionend", schedule); /* and so does the scene's own entrance */
    /* the scene's own motion (water, birds, reeds) rests while the scene is out of sight */
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { scene.classList.toggle("is-still", !es[es.length - 1].isIntersecting); }).observe(scene);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(schedule);
    /* Puppy alone naps through Sunny's engine, whose own "came close" test watches Sunny: wake the pup when the pointer nears it */
    window.addEventListener("pointermove", function (e) {
      if (!A || A.kind !== "puppy" || mode !== "hero" || !window.Sunny) return;
      var s = window.Sunny.sense && window.Sunny.sense(); if (!s || !s.asleep) return;
      var r = A.chr.getBoundingClientRect();
      if (Math.hypot(e.clientX - (r.left + r.width / 2), e.clientY - (r.top + r.height / 2)) < r.width * 1.3) window.Sunny.wake();
    }, { passive: true });
    /* a different companion chosen in the preferences, or the recruiter view switched: hand the spot over */
    if (window.Sunny && window.Sunny.on) window.Sunny.on("mode", function () { release(); retry(40); });
    if (window.MutationObserver) new MutationObserver(schedule).observe(document.body, { attributes: true, attributeFilter: ["class"] });
    return true;
  }
  var tries = 0;
  (function wait() { if (hook()) return; if (++tries < 80) setTimeout(wait, 150); })();
})();
