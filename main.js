/* Portfolio Motion: the page as one day on the lake.
   GSAP is the only animation engine, Lenis the only smooth scroll (wired to ScrollTrigger), Three.js only for the hero's water.
   Under prefers-reduced-motion nothing here animates: no Lenis, no timelines, no shader, everything in its final state. */
(function () {
  "use strict";

  const root = document.documentElement;
  const $ = (s, el) => (el || document).querySelector(s);
  const $$ = (s, el) => Array.from((el || document).querySelectorAll(s));
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches || root.classList.contains("reduce-motion"); /* system setting or the live preferences panel */
  const hasGsap = typeof window.gsap !== "undefined" && typeof window.ScrollTrigger !== "undefined";
  const motion = hasGsap && !reduce;
  const cleanups = [];

  /* ---------- Header: the live site's behaviour (script.js) ----------
     Theme button, the sliding indicator and active section, the floating state after 140px, the reading-progress line and
     the back-to-top button. prefs.js (loaded before this file) builds the menu drawer and the accessibility panel. */
  const nav = $(".nav"), pill = $(".nav__pill"), indicator = $(".nav__indicator"), progress = $(".progress");
  const links = $$(".nav__link");
  let activeLink = $(".nav__link.is-active") || links[0];
  const toggle = $("#themeToggle");
  toggle.addEventListener("click", () => {
    const dark = root.getAttribute("data-theme") !== "dark";
    try { localStorage.setItem("theme", dark ? "dark" : "light"); } catch (e) { /* private mode */ }
    if (window.Prefs) window.Prefs.changed();
    else { if (dark) root.setAttribute("data-theme", "dark"); else root.removeAttribute("data-theme"); }
    document.dispatchEvent(new CustomEvent("pm:theme"));
  });
  window.addEventListener("prefs:change", () => document.dispatchEvent(new CustomEvent("pm:theme")));

  function moveIndicator(el) {
    if (!indicator || !el) return;
    indicator.style.left = el.offsetLeft + "px"; indicator.style.top = el.offsetTop + "px"; indicator.style.width = el.offsetWidth + "px";
  }
  function setActive(id) {
    links.forEach((a) => {
      const on = a.getAttribute("href") === "#" + id;
      a.classList.toggle("is-active", on);
      if (on) { activeLink = a; a.setAttribute("aria-current", "true"); } else a.removeAttribute("aria-current");
    });
    moveIndicator(activeLink);
  }
  requestAnimationFrame(() => { moveIndicator(activeLink); nav.classList.add("is-ready"); });
  window.addEventListener("resize", () => moveIndicator(activeLink));
  links.forEach((a) => { a.addEventListener("mouseenter", () => moveIndicator(a)); a.addEventListener("focus", () => moveIndicator(a)); });
  if (pill) pill.addEventListener("mouseleave", () => moveIndicator(activeLink));
  const sections = links.map((a) => $(a.getAttribute("href"))).filter(Boolean);
  const seen = {};
  const spy = new IntersectionObserver((entries) => {
    entries.forEach((en) => { seen[en.target.id] = en.isIntersecting ? en.intersectionRatio : 0; });
    let best = null;
    sections.forEach((s) => { if (seen[s.id] && (!best || seen[s.id] > seen[best])) best = s.id; });
    if (best) setActive(best);
  }, { rootMargin: "-30% 0px -50% 0px", threshold: [0, 0.1, 0.25, 0.5, 0.75, 1] });
  sections.forEach((s) => spy.observe(s));

  const toTop = document.createElement("button");
  toTop.type = "button"; toTop.className = "to-top"; toTop.setAttribute("aria-label", "Back to top");
  toTop.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';
  document.body.appendChild(toTop);
  toTop.addEventListener("click", () => {
    if (window.__pmLenis) window.__pmLenis.scrollTo(0, { duration: 1.2 }); else window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
    const first = $(".nav__brand"); if (first) first.focus({ preventScroll: true });
  });
  let floating = false;
  function onScroll() {
    const y = window.scrollY, max = root.scrollHeight - innerHeight;
    if (progress) progress.style.transform = "scaleX(" + (max > 0 ? y / max : 0) + ")";
    toTop.classList.toggle("is-on", y > 600);
    const f = y > 140;
    if (f !== floating) { floating = f; nav.classList.toggle("is-floating", f); moveIndicator(activeLink); }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  /* the accessibility panel's Reduce motion and text size take effect at once: motion changes reload the page in its new mode,
     text size re-measures the scroll effects */
  const startReduce = root.classList.contains("reduce-motion");
  let lastZ = getComputedStyle(root).getPropertyValue("--z");
  window.addEventListener("prefs:change", () => {
    if (root.classList.contains("reduce-motion") !== startReduce) { location.reload(); return; }
    const z = getComputedStyle(root).getPropertyValue("--z");
    if (z !== lastZ) { lastZ = z; if (window.ScrollTrigger) setTimeout(() => ScrollTrigger.refresh(), 60); }
  });
  /* the page behind an open panel stays still */
  new MutationObserver(() => {
    const l = window.__pmLenis; if (!l) return;
    if (document.body.matches(".prefs-open, .lb-open, .nav-open")) l.stop(); else l.start();
  }).observe(document.body, { attributes: true, attributeFilter: ["class"] });
  /* the rail steps aside over the dark footer, where its labels would be lost */
  const foot = $(".foot");
  if (foot) new IntersectionObserver(([en]) => root.classList.toggle("is-foot", en.isIntersecting), { rootMargin: "0px 0px -12% 0px" }).observe(foot);

  /* ---------- Copy the address ---------- */
  const copyBtn = $("#copyBtn"), copied = $("#copied");
  copyBtn.addEventListener("click", async () => {
    const mail = copyBtn.dataset.mail;
    try { await navigator.clipboard.writeText(mail); copied.textContent = "Copied to the clipboard"; }
    catch (e) { copied.textContent = mail; }
    clearTimeout(copyBtn._t); copyBtn._t = setTimeout(() => { copied.textContent = ""; }, 3200);
  });

  /* ---------- The closing lake: the hero's drawing at the end of the day, with Puppy and without Sunny ---------- */
  const heroLake = $("#heroLake"), dusk = $("#duskLake");
  if (heroLake && dusk) {
    $$(":scope > *", heroLake).forEach((el) => {
      if (el.matches(".hero__slot, canvas, svg[width='0'], .lk-shore, .lk-reeds--l")) return;
      const c = el.cloneNode(true);
      c.removeAttribute("id");
      $$("[id]", c).forEach((n) => n.removeAttribute("id"));
      dusk.appendChild(c);
    });
    dusk.classList.add("hero__scene--lake");
    dusk.insertAdjacentHTML("beforeend", '<div class="hero__slot hero__slot--pup"><img class="hero__pup" src="assets/img/puppy.svg" alt="" width="140" height="154" /></div>');
  }

  /* ---------- The lake's own CSS loops rest while the lake is off screen ---------- */
  $$(".lake").forEach((lk) => {
    const io = new IntersectionObserver(([en]) => lk.classList.toggle("is-still", !en.isIntersecting), { rootMargin: "80px" });
    io.observe(lk);
  });

  /* ---------- Playground: nine pieces first, then View all (live extras.js) ---------- */
  const galleryAll = $("#galleryAll"), gallery = $("#gallery");
  if (galleryAll && gallery) {
    $$(".piece", gallery).forEach((el, i) => { if (i >= 10) el.classList.add("is-more"); });
    galleryAll.addEventListener("click", () => {
      gallery.classList.add("show-all"); galleryAll.setAttribute("aria-expanded", "true");
      $$(".piece", gallery).forEach((el) => { el.classList.add("is-in"); el.style.opacity = ""; el.style.transform = ""; });
      if (window.ScrollTrigger) ScrollTrigger.refresh();
    });
  }

  /* ---------- Gallery lightbox (live script.js) ---------- */
  const pieces = $$("#gallery .piece"), lb = $("#lightbox");
  if (lb && pieces.length) {
    const lbImg = $("#lightboxImg"), lbTitle = $("#lightboxTitle"), lbMeta = $("#lightboxMeta");
    let lbIndex = 0, lastFocus = null;
    const show = (i, from) => {
      lbIndex = (i + pieces.length) % pieces.length;
      const p = pieces[lbIndex], img = $("img", p), t = $(".piece__title", p);
      lbImg.style.setProperty("--lb-bg", p.style.getPropertyValue("--piece-bg") || "transparent");
      lbImg.src = p.getAttribute("href"); lbImg.alt = img.getAttribute("alt");
      lbTitle.textContent = t ? t.textContent : img.getAttribute("alt");
      lbMeta.textContent = (lbIndex + 1) + " / " + pieces.length;
      const go = () => {
        if (reduce) return;
        if (from) {
          const a = from.getBoundingClientRect(), b = lbImg.getBoundingClientRect();
          lbImg.animate([{ transform: "translate(" + (a.left - b.left) + "px," + (a.top - b.top) + "px) scale(" + a.width / b.width + "," + a.height / b.height + ")", borderRadius: "14px" }, { transform: "none", borderRadius: "14px" }], { duration: 520, easing: "cubic-bezier(0.2, 0.8, 0.2, 1)" });
        } else lbImg.animate([{ opacity: 0, transform: "scale(0.96)" }, { opacity: 1, transform: "none" }], { duration: 320, easing: "ease-out" });
      };
      if (lbImg.complete && lbImg.naturalWidth) go(); else lbImg.onload = go;
    };
    const open = (i, from) => {
      lastFocus = document.activeElement; lb.hidden = false; document.body.classList.add("lb-open");
      if (window.__pmLenis) window.__pmLenis.stop();
      requestAnimationFrame(() => lb.classList.add("is-open"));
      show(i, from); $(".lightbox__close", lb).focus();
    };
    const close = () => {
      lb.classList.remove("is-open"); document.body.classList.remove("lb-open");
      if (window.__pmLenis) window.__pmLenis.start();
      setTimeout(() => { lb.hidden = true; lbImg.removeAttribute("src"); }, 300);
      if (lastFocus) lastFocus.focus();
    };
    pieces.forEach((p, i) => p.addEventListener("click", (e) => { if (e.metaKey || e.ctrlKey) return; e.preventDefault(); open(i, $("img", p)); }));
    lb.addEventListener("click", (e) => {
      const act = e.target.getAttribute("data-lb");
      if (act === "close" || e.target === lb) close(); else if (act === "prev") show(lbIndex - 1); else if (act === "next") show(lbIndex + 1);
    });
    document.addEventListener("keydown", (e) => {
      if (lb.hidden) return;
      if (e.key === "Escape") close(); else if (e.key === "ArrowLeft") show(lbIndex - 1); else if (e.key === "ArrowRight") show(lbIndex + 1);
    });
  }

  /* ---------- "Ask Sunny" buttons open the chat (live extras.js) ---------- */
  $$("[data-ask]").forEach((btn) => btn.addEventListener("click", () => {
    const api = window.SunnyAsk; if (!api) return;
    const q = btn.getAttribute("data-ask"); if (q) api.ask(q); else api.open();
  }));

  /* ---------- Process drawings: one tile plays at a time ---------- */
  const bento = $(".pbento.track"), tiles = $$(".pbento__tile", bento);
  let playing = -1;
  function play(i) {
    if (!bento || i === playing) return;
    playing = i;
    tiles.forEach((t) => t.classList.remove("is-play"));
    void bento.offsetWidth; /* restart the CSS animations */
    if (tiles[i]) tiles[i].classList.add("is-play");
  }

  if (!motion) {
    /* final states only; the drawings rest on their finished frame */
    document.documentElement.classList.add("is-static");
    return finish();
  }

  /* ========================================================== Motion from here on ========================================================== */
  gsap.registerPlugin(ScrollTrigger);
  let water = null; /* the Three.js water, made at the end of this block; the intro only asks it to show once it exists */

  /* Lenis, the only smooth scroll, driven by GSAP's ticker so ScrollTrigger reads the same frame */
  const lenis = new Lenis({ lerp: 0.1, smoothWheel: true, wheelMultiplier: 1, prevent: (node) => !!(node.closest && node.closest("#prefs, .ask, #keys, .lightbox, .ins__panel, .nav__drawer")) }); /* panels scroll themselves */
  window.__pmLenis = lenis;
  lenis.on("scroll", ScrollTrigger.update);
  const tick = (t) => lenis.raf(t * 1000);
  gsap.ticker.add(tick);
  gsap.ticker.lagSmoothing(0);
  cleanups.push(() => { gsap.ticker.remove(tick); lenis.destroy(); });
  /* in-page links glide, then hand focus to the section */
  document.addEventListener("click", (e) => {
    const a = e.target.closest('a[href^="#"]');
    if (!a) return;
    const id = a.getAttribute("href");
    const target = id === "#top" ? $("#top") : $(id);
    if (!target) return;
    e.preventDefault();
    lenis.scrollTo(id === "#top" ? 0 : target, { offset: id === "#top" ? 0 : -24, duration: 1.3, onComplete: () => {
      if (!target.hasAttribute("tabindex")) target.setAttribute("tabindex", "-1");
      target.focus({ preventScroll: true });
    } });
    history.replaceState(null, "", id);
  });

  /* Headings word by word. The full text stays in a visually hidden copy for screen readers; the words are aria-hidden decoration.
     Element children (the yellow marker) are kept and split inside. */
  function split(el) {
    if (el.dataset.done) return $$(".split-w", el);
    const readable = document.createElement("span");
    readable.className = "sr";
    readable.textContent = el.textContent.replace(/​/g, "").replace(/\s+/g, " ").trim();
    const visual = document.createElement("span");
    visual.setAttribute("aria-hidden", "true");
    const walk = (from, to) => {
      Array.from(from.childNodes).forEach((n) => {
        if (n.nodeType === 3) {
          n.textContent.split(/(\s+)/).forEach((part) => {
            if (!part) return;
            if (/^\s+$/.test(part)) { to.appendChild(document.createTextNode(" ")); return; }
            const w = document.createElement("span"); w.className = "split-w"; w.textContent = part; to.appendChild(w);
          });
        } else if (n.nodeType === 1) {
          const c = n.cloneNode(false); to.appendChild(c); walk(n, c);
        }
      });
    };
    walk(el, visual);
    el.textContent = "";
    el.append(readable, visual);
    el.dataset.done = "1";
    return $$(".split-w", visual);
  }

  /* ---------- 01 · Sunrise: the intro. Copy and buttons are readable and clickable from the first frame. ---------- */
  const heroWords = split($("#heroTitle"));
  const heroMk = $("#heroTitle .mk");
  if (heroMk) heroMk.classList.add("is-drawing");
  /* while the loading film plays (html.sl-on) the intro waits, then runs as the film hands over */
  const afterFilm = (tl) => {
    if (!root.classList.contains("sl-on")) return;
    tl.pause(0);
    const mo = new MutationObserver(() => { if (!root.classList.contains("sl-on")) { mo.disconnect(); tl.play(0); } });
    mo.observe(root, { attributes: true, attributeFilter: ["class"] });
  };
  const intro = gsap.timeline({ defaults: { ease: "power3.out" } });
  intro
    .fromTo(".hero__dawn", { opacity: 0.55 }, { opacity: 0, duration: 1.1, ease: "sine.inOut" }, 0)
    .fromTo("#heroLake .lk-sun", { yPercent: 42 }, { yPercent: 0, duration: 1.35 }, 0.15)
    .fromTo(heroWords, { y: "0.16em", opacity: 0.55 }, { y: 0, opacity: 1, duration: 0.9, stagger: 0.08 }, 0.45)
    .fromTo(heroMk, { "--mk": 0 }, { "--mk": 1, duration: 0.6, ease: "power2.inOut" }, 1.05)
    .fromTo(".hero [data-in]", { y: 10, opacity: 0.6 }, { y: 0, opacity: 1, duration: 0.7, stagger: 0.1 }, 0.7)
    .add(() => { if (water) water.show(); }, 1.2);
  afterFilm(intro);

  const mm = gsap.matchMedia();

  mm.add({ wide: "(min-width: 1024px)", narrow: "(max-width: 1023px)" }, (ctx) => {
    const { wide } = ctx.conditions;

    /* the hero holds for half a screen: the sun climbs, the headline lifts away */
    if (wide) {
      gsap.timeline({ scrollTrigger: { trigger: "#top", start: "top top", end: "+=50%", pin: true, scrub: 0.6, anticipatePin: 1 } })
        .to("#heroLake .lk-sun", { yPercent: -22, ease: "none" }, 0)
        .to(".hero__copy", { y: -60, opacity: 0.25, ease: "none" }, 0);
    } else {
      gsap.to("#heroLake .lk-sun", { yPercent: -16, ease: "none", scrollTrigger: { trigger: "#top", start: "top top", end: "bottom top", scrub: true } });
    }

    /* 03 · Midday: the process strip slides sideways on wide screens, one drawing playing at a time */
    if (wide && bento) {
      root.classList.add("is-rail");
      const pin = $("#processPin");
      /* the section's heading rides in the pinned screen with the tiles, so the screen is the whole section, not tiles and empty space */
      const head = $("#process > .wrap");
      if (head) pin.prepend(head);
      /* how far the strip slides: until the last card's right edge meets the column's right edge. Measured on screen and turned
         back into page pixels, so it holds at any page scale (body zoom) and screen width. */
      const dist = () => {
        const z = parseFloat(getComputedStyle(document.body).zoom) || 1;
        const x = gsap.getProperty(bento, "x") || 0;                                   /* current slide, in page px */
        const lastRight = bento.lastElementChild.getBoundingClientRect().right - x * z; /* where the last card ends unslid, on screen */
        const colLeft = $("#process .sec__head").getBoundingClientRect().left;          /* the column's left edge, on screen */
        return Math.max(0, (lastRight - (innerWidth - colLeft)) / z);
      };
      /* the slide takes the first 72% of the pin; the last 28% is a rest with card 04 fully in view, so the page never moves on
         while the strip is still catching up with the scroll */
      const SLIDE = 0.72, REST = 0.28;
      const len = () => dist() / SLIDE;
      gsap.timeline({
        scrollTrigger: {
          trigger: pin, start: "top top", end: () => "+=" + len(), pin: true, scrub: 0.35, invalidateOnRefresh: true,
          onToggle: (self) => { bento.classList.toggle("is-on", self.isActive || self.progress > 0); root.classList.toggle("is-strip", self.isActive); },
          onUpdate: (self) => play(Math.min(tiles.length - 1, Math.round(Math.min(1, self.progress / SLIDE) * (tiles.length - 1)))),
          onEnter: () => { bento.classList.add("is-on"); playing = -1; play(0); }
        }
      })
        .to(bento, { x: () => -dist(), ease: "none", duration: SLIDE })
        .to({}, { duration: REST });
      return () => { root.classList.remove("is-rail", "is-strip"); gsap.set(bento, { clearProps: "transform" }); if (head) $("#process").prepend(head); };
    }

    /* narrow screens: the tiles stack, and they take turns every 4 seconds while the section is on screen */
    let timer = 0, i = 0;
    const st = ScrollTrigger.create({
      trigger: bento, start: "top 75%", end: "bottom 25%",
      onToggle: (self) => {
        clearInterval(timer);
        bento.classList.toggle("is-on", self.isActive);
        if (self.isActive) { playing = -1; play(i); timer = setInterval(() => { i = (i + 1) % tiles.length; play(i); }, 4000); }
      }
    });
    return () => { clearInterval(timer); st.kill(); };
  });

  /* section headings, word by word, once */
  $$(".sec [data-split]").forEach((h) => {
    const words = split(h);
    const mk = $(".mk", h);
    if (mk) mk.classList.add("is-drawing");
    gsap.timeline({ scrollTrigger: { trigger: h, start: "top 86%", once: true } })
      .from(words, { y: "0.55em", opacity: 0, duration: 0.8, ease: "power3.out", stagger: 0.06 })
      .fromTo(mk, { "--mk": 0 }, { "--mk": 1, duration: 0.55, ease: "power2.inOut" }, "-=0.35");
  });
  /* supporting copy follows its heading */
  $$(".sec__head").forEach((head) => {
    gsap.from($$(".label, .sec__intro", head), { y: 16, opacity: 0, duration: 0.7, ease: "power3.out", stagger: 0.08, scrollTrigger: { trigger: head, start: "top 88%", once: true } });
  });

  /* 02 · Morning: covers rise past a waterline */
  $$(".wpiece").forEach((p) => {
    const frame = $(".wpiece__frame", p), cv = $(".wpiece__art", p), txt = $$(".wpiece__txt > *", p);
    gsap.timeline({ scrollTrigger: { trigger: p, start: "top 82%", once: true }, defaults: { ease: "power3.out" } })
      .fromTo(frame, { clipPath: "inset(100% 0% 0% 0% round 26px)" }, { clipPath: "inset(0% 0% 0% 0% round 26px)", duration: 1.1, clearProps: "clipPath" })
      .from(cv, { y: 60, duration: 1.2 }, 0.1)
      .from(txt, { y: 18, opacity: 0, duration: 0.7, stagger: 0.07 }, 0.25);
  });
  gsap.from(".rows li", { y: 16, opacity: 0, duration: 0.6, ease: "power3.out", stagger: 0.07, scrollTrigger: { trigger: ".rows", start: "top 88%", once: true } });
  gsap.from(".prin", { y: 18, opacity: 0, duration: 0.7, ease: "power3.out", scrollTrigger: { trigger: ".prin", start: "top 90%", once: true } });

  /* 04 · Playground: the kinds, then the pieces rise in turn (the hidden ones are left alone until View all) */
  gsap.from(".pg__kinds li", { y: 16, opacity: 0, duration: 0.6, ease: "power3.out", stagger: 0.07, scrollTrigger: { trigger: ".pg__kinds", start: "top 88%", once: true } });
  ScrollTrigger.batch("#gallery .piece:not(.is-more)", { start: "top 92%", once: true, onEnter: (els) => gsap.from(els, { y: 40, opacity: 0, duration: 0.8, ease: "power3.out", stagger: 0.08 }) });

  /* 05 · AI: the rows, then the Sunny card */
  gsap.from(".ai__row", { y: 18, opacity: 0, duration: 0.6, ease: "power3.out", stagger: 0.08, scrollTrigger: { trigger: ".ai__list", start: "top 88%", once: true } });
  gsap.from(".sunny-can", { y: 24, opacity: 0, duration: 0.8, ease: "power3.out", scrollTrigger: { trigger: ".sunny-can", start: "top 90%", once: true } });

  /* 04 · Golden hour: the portrait warms as it comes up, the numbers count once */
  gsap.fromTo(".about__glow", { opacity: 0 }, { opacity: 1, ease: "none", scrollTrigger: { trigger: ".ab", start: "top 80%", end: "center 50%", scrub: true } });
  gsap.fromTo(".about__photo img", { scale: 1.08 }, { scale: 1, ease: "none", scrollTrigger: { trigger: ".ab", start: "top bottom", end: "bottom top", scrub: true } });
  gsap.from([".ab__lede", ".ab__nums > div"], { y: 18, opacity: 0, duration: 0.7, ease: "power3.out", stagger: 0.07, scrollTrigger: { trigger: ".ab__main", start: "top 80%", once: true } });
  /* the line climbs as you read: each stop lights when the yellow reaches it */
  const path = $(".ab__path"), stops = $$(".ab__stop");
  if (path) {
    gsap.fromTo(path, { "--fill": 0 }, { "--fill": 1, ease: "none", scrollTrigger: { trigger: path, start: "top 70%", end: "bottom 60%", scrub: true,
      onUpdate: (self) => stops.forEach((s, i) => s.classList.toggle("is-lit", self.progress >= i / Math.max(1, stops.length - 1) - 0.02)) } });
    stops.forEach((s) => gsap.from(s, { x: 18, opacity: 0, duration: 0.7, ease: "power3.out", scrollTrigger: { trigger: s, start: "top 85%", once: true } }));
  }
  gsap.from(".ab__next", { y: 18, opacity: 0, duration: 0.7, ease: "power3.out", scrollTrigger: { trigger: ".ab__next", start: "top 92%", once: true } });
  $$(".stat").forEach((el) => {
    const n = parseFloat(el.dataset.count), suffix = el.dataset.suffix || "";
    const sr = document.createElement("span"); sr.className = "sr"; sr.textContent = el.textContent;
    el.after(sr); el.setAttribute("aria-hidden", "true");
    const o = { v: 0 };
    gsap.to(o, { v: n, duration: 1.4, ease: "power2.out", scrollTrigger: { trigger: el, start: "top 90%", once: true }, onStart: () => { el.textContent = "0" + suffix; }, onUpdate: () => { el.textContent = Math.round(o.v) + suffix; } });
  });

  /* 05 · Dusk: the sun (or the moon) sets into the lake as the page ends */
  gsap.fromTo("#duskLake .lk-sun", { yPercent: -24 }, { yPercent: 36, ease: "none", scrollTrigger: { trigger: "#contact", start: "top 60%", end: "bottom bottom", scrub: true } });
  gsap.from([".mail", ".contact__act > *", ".facts > div"], { y: 18, opacity: 0, duration: 0.7, ease: "power3.out", stagger: 0.06, scrollTrigger: { trigger: ".mail", start: "top 88%", once: true } });
  gsap.from(".foot__grid > *", { y: 16, opacity: 0, duration: 0.6, ease: "power3.out", stagger: 0.07, scrollTrigger: { trigger: ".foot", start: "top 95%", once: true } });
  gsap.to("#duskLake .hero__pup", { scaleY: 0.965, transformOrigin: "50% 100%", duration: 1.9, ease: "sine.inOut", yoyo: true, repeat: -1 });

  /* ---------- The water: Three.js, one canvas, one job ---------- */
  water = makeWater($("#water"), heroLake);
  cleanups.push(() => water.dispose());

  return finish();

  /* ========================================================== helpers ========================================================== */
  function finish() {
    if (hasGsap) {
      const refresh = () => ScrollTrigger.refresh();
      if (document.fonts && document.fonts.ready) document.fonts.ready.then(refresh);
      window.addEventListener("load", refresh, { once: true });
    }
    window.addEventListener("pagehide", () => { cleanups.forEach((f) => { try { f(); } catch (e) { /* already gone */ } }); if (hasGsap) ScrollTrigger.getAll().forEach((s) => s.kill()); }, { once: true });
  }

  function makeWater(canvas, scene) {
    const api = { show() { this.wanted = true; if (this.ready) canvas.classList.add("is-on"); }, dispose() {}, wanted: false, ready: false };
    if (!canvas || !scene) return api;
    /* WebGL first, so a device without it never downloads Three.js */
    try { const t = document.createElement("canvas"); if (!(t.getContext("webgl2") || t.getContext("webgl"))) return api; } catch (e) { return api; }

    import("https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js").then((THREE) => {
      const DPR = Math.min(window.devicePixelRatio || 1, 1.5);
      let renderer;
      try { renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: false, premultipliedAlpha: true, powerPreference: "low-power" }); }
      catch (e) { canvas.remove(); return; }
      renderer.setPixelRatio(DPR);
      renderer.setClearColor(0x000000, 0);
      const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
      const sceneGL = new THREE.Scene();
      const paper = document.createElement("canvas");
      const ctx = paper.getContext("2d");
      const tex = new THREE.CanvasTexture(paper);
      tex.minFilter = THREE.LinearFilter; tex.magFilter = THREE.LinearFilter; tex.generateMipmaps = false;
      const rip = [new THREE.Vector3(0, 0, -99), new THREE.Vector3(0, 0, -99), new THREE.Vector3(0, 0, -99), new THREE.Vector3(0, 0, -99)];
      const uni = { uTex: { value: tex }, uTime: { value: 0 }, uRes: { value: new THREE.Vector2(1, 1) }, uRip: { value: rip }, uAlpha: { value: 0.24 } };
      const mat = new THREE.ShaderMaterial({
        uniforms: uni, transparent: true, depthTest: false, depthWrite: false,
        vertexShader: "varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0.0, 1.0); }",
        fragmentShader: [
          "precision mediump float;",
          "uniform sampler2D uTex; uniform float uTime; uniform vec2 uRes; uniform vec3 uRip[4]; uniform float uAlpha; varying vec2 vUv;",
          "void main(){",
          "  vec2 uv = vUv; float depth = 1.0 - uv.y; float t = uTime;",
          /* slow swell: rows of the reflection slide against each other, more with depth */
          "  vec2 off = vec2(sin(uv.y * 92.0 - t * 1.5) * 0.0032 * (0.35 + depth) + sin(uv.y * 31.0 + t * 0.8) * 0.0018, sin(uv.x * 13.0 + t * 0.6) * 0.004 * depth);",
          /* the visitor's ripples: rings that spread and fade over three seconds */
          "  for (int i = 0; i < 4; i++) { float age = t - uRip[i].z; if (age > 0.0 && age < 3.0) {",
          "    vec2 d = (uv - uRip[i].xy) * vec2(uRes.x / uRes.y, 1.0); float r = length(d);",
          "    float w = sin(r * 70.0 - age * 10.0) * exp(-r * 5.0) * (1.0 - age / 3.0) * smoothstep(age * 0.5 + 0.05, age * 0.5, r);",
          "    off += normalize(d + 1e-5) * w * 0.012; } }",
          "  vec4 c = texture2D(uTex, uv + off);",
          /* the drawn lake's ripples are horizontal bars, so the reflection breaks into soft streaks too */
          "  float streak = 0.72 + 0.28 * sin(uv.y * uRes.y * 0.42 + sin(uv.x * 7.0 + t * 0.9) * 2.2);",
          "  float a = c.a * uAlpha * streak * smoothstep(1.0, 0.1, depth);",
          "  gl_FragColor = vec4(c.rgb * a, a);",
          "}"
        ].join("\n")
      });
      const quad = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat);
      sceneGL.add(quad);

      /* the texture: the headline, mirrored and squashed into the water band the way a reflection foreshortens */
      function paint() {
        const r = canvas.getBoundingClientRect();
        if (!r.width || !r.height) return;
        const w = Math.round(r.width * DPR), h = Math.round(r.height * DPR);
        paper.width = w; paper.height = h;
        uni.uRes.value.set(w, h);
        ctx.clearRect(0, 0, w, h);
        const h1 = $("#heroTitle"), words = $$(".split-w", h1);
        if (!words.length) return;
        const cs = getComputedStyle(h1);
        const css = getComputedStyle(root);
        const ink = css.getPropertyValue("--ink").trim() || "#15161a";
        const top = Math.min.apply(null, words.map((n) => n.getBoundingClientRect().top));
        const span = r.top - top;
        if (span <= 0) return;
        const k = (r.height * 0.82) / span;
        ctx.font = cs.fontWeight + " " + parseFloat(cs.fontSize) * DPR + "px " + cs.fontFamily;
        if ("letterSpacing" in ctx) ctx.letterSpacing = (parseFloat(cs.letterSpacing) || 0) * DPR + "px";
        ctx.textBaseline = "bottom";
        const mk = $(".mk .split-w", h1) ? $(".mk", h1).getBoundingClientRect() : null;
        if (mk) {
          ctx.save(); ctx.fillStyle = "rgba(255, 213, 74, 0.85)";
          const d1 = (r.top - mk.bottom) * k, d2 = (r.top - (mk.top + mk.height * 0.46)) * k;
          ctx.fillRect((mk.left - r.left) * DPR, d1 * DPR, mk.width * DPR, (d2 - d1) * DPR);
          ctx.restore();
        }
        ctx.fillStyle = ink;
        words.forEach((n) => {
          const b = n.getBoundingClientRect();
          ctx.save();
          ctx.translate((b.left - r.left) * DPR, (r.top - b.bottom) * k * DPR);
          ctx.scale(1, -k);
          ctx.fillText(n.textContent, 0, 0);
          ctx.restore();
        });
        tex.needsUpdate = true;
        uni.uAlpha.value = root.dataset.theme === "dark" ? 0.2 : 0.24;
      }
      function size() {
        const r = canvas.getBoundingClientRect();
        renderer.setSize(r.width, r.height, false);
        paint();
      }

      /* ripples from the pointer, at most one every 140 ms; a tap makes one too */
      let last = 0, lx = -1e3, ly = -1e3, next = 0;
      function ripple(x, y) {
        const r = canvas.getBoundingClientRect();
        if (x < r.left || x > r.right || y < r.top || y > r.bottom) return;
        const now = performance.now();
        if (now - last < 140 || Math.hypot(x - lx, y - ly) < 26) return;
        last = now; lx = x; ly = y;
        rip[next].set((x - r.left) / r.width, 1 - (y - r.top) / r.height, uni.uTime.value);
        next = (next + 1) % rip.length;
      }
      const onMove = (e) => ripple(e.clientX, e.clientY);
      const host = $("#top");
      host.addEventListener("pointermove", onMove, { passive: true });
      host.addEventListener("pointerdown", onMove, { passive: true });

      /* render only while the hero is on screen and the tab is visible */
      let raf = 0, onScreen = true, t0 = performance.now();
      const loop = (now) => { uni.uTime.value = (now - t0) / 1000; renderer.render(sceneGL, cam); raf = requestAnimationFrame(loop); };
      const run = () => { if (!raf && onScreen && !document.hidden) raf = requestAnimationFrame(loop); };
      const stop = () => { cancelAnimationFrame(raf); raf = 0; };
      const io = new IntersectionObserver(([en]) => { onScreen = en.isIntersecting; onScreen ? run() : stop(); });
      io.observe(canvas);
      const onVis = () => (document.hidden ? stop() : run());
      document.addEventListener("visibilitychange", onVis);
      const ro = new ResizeObserver(size);
      ro.observe(canvas);
      const onTheme = () => paint();
      document.addEventListener("pm:theme", onTheme);
      const onLost = (e) => { e.preventDefault(); api.dispose(); canvas.remove(); };
      canvas.addEventListener("webglcontextlost", onLost);

      const fontsReady = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
      fontsReady.then(() => { size(); api.ready = true; if (api.wanted) canvas.classList.add("is-on"); run(); });

      api.dispose = () => {
        stop(); io.disconnect(); ro.disconnect();
        document.removeEventListener("visibilitychange", onVis); document.removeEventListener("pm:theme", onTheme);
        host.removeEventListener("pointermove", onMove); host.removeEventListener("pointerdown", onMove);
        canvas.removeEventListener("webglcontextlost", onLost);
        quad.geometry.dispose(); mat.dispose(); tex.dispose(); renderer.dispose();
      };
    }).catch(() => { /* no network or no module support: the drawn lake stays as it is */ });
    return api;
  }
})();
