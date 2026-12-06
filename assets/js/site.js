/* Flowsmart Electrical — shared behaviour.
   IntersectionObserver reveals everywhere; the landing hero animates in CSS,
   so no third-party animation library sits in front of first paint. */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");
  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion) document.documentElement.classList.add("no-motion");

  /* ---------------------------------------------------- sticky header --- */
  var header = document.querySelector(".site-header");
  var root = document.documentElement, ticking = false;
  function onScroll() {
    if (header) header.classList.toggle("scrolled", window.scrollY > 80);
    // reading-progress hairline under the header (CSS reads --sp, 0..1)
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(function () {
        var max = root.scrollHeight - window.innerHeight;
        root.style.setProperty("--sp", max > 0 ? Math.min(1, window.scrollY / max).toFixed(4) : 0);
        ticking = false;
      });
    }
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ------------------------------------------------------- mobile nav --- */
  var burger = document.querySelector(".nav-burger");
  var mobileNav = document.querySelector(".mobile-nav");
  if (burger && mobileNav) {
    var navCloseTimer = null;

    function openNav() {
      clearTimeout(navCloseTimer);
      mobileNav.hidden = false;
      document.body.classList.add("nav-open");
      document.body.style.overflow = "hidden";
      burger.setAttribute("aria-expanded", "true");
      burger.setAttribute("aria-label", "Close menu");
      // next frame, so the transition has a start state to animate from
      requestAnimationFrame(function () {
        requestAnimationFrame(function () { mobileNav.classList.add("is-in"); });
      });
    }

    function closeNav() {
      mobileNav.classList.remove("is-in");
      document.body.classList.remove("nav-open");
      document.body.style.overflow = "";
      burger.setAttribute("aria-expanded", "false");
      burger.setAttribute("aria-label", "Open menu");
      // keep it in the flow until the fade finishes, then take it out
      clearTimeout(navCloseTimer);
      navCloseTimer = setTimeout(function () { mobileNav.hidden = true; }, 300);
    }

    function navIsOpen() { return burger.getAttribute("aria-expanded") === "true"; }

    burger.addEventListener("click", function (e) {
      e.preventDefault();
      if (navIsOpen()) closeNav(); else openNav();
    });

    /* Follow the link, but close the panel first so the destination page
       never inherits a locked body or a half-faded overlay. */
    mobileNav.addEventListener("click", function (e) {
      if (e.target.closest("a")) closeNav();
    });

    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && navIsOpen()) { closeNav(); burger.focus(); }
    });

    /* Rotating to landscape can cross the 900px breakpoint, which hides the
       burger — without this the panel would be stuck open with no way out. */
    window.addEventListener("resize", function () {
      if (window.innerWidth > 900 && navIsOpen()) closeNav();
    });

    /* Back/forward cache restores can replay a stale open state. */
    window.addEventListener("pageshow", function (e) {
      if (e.persisted && navIsOpen()) closeNav();
    });
  }

  /* --------------------------------------------------- scroll reveals --- */
  var revealables = [].slice.call(document.querySelectorAll(".rv, .rv-clip, .step-card"));
  if (reduceMotion) {
    revealables.forEach(function (el) { el.classList.add("in"); });
  } else if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          io.unobserve(entry.target); // once: true
        }
      });
    }, { rootMargin: "0px 0px -20% 0px", threshold: 0.01 }); // fires ~80% viewport
    revealables.forEach(function (el) { io.observe(el); });
  } else {
    revealables.forEach(function (el) { el.classList.add("in"); });
  }

  /* -------------------------------------------------- stat counters --- */
  /* The real figure is in the HTML (no-JS and crawlers see it); with motion
     allowed it counts up from zero the first time it scrolls into view. */
  var counters = [].slice.call(document.querySelectorAll("[data-count]"));
  if (counters.length && !reduceMotion && "IntersectionObserver" in window) {
    var runCount = function (el) {
      var target = parseInt(el.getAttribute("data-count"), 10) || 0, t0 = null, dur = 1400;
      function step(ts) {
        if (t0 === null) t0 = ts;
        var p = Math.min(1, (ts - t0) / dur), e = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(target * e);
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    };
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var el = entry.target;
        if (entry.isIntersecting) { runCount(el); cio.unobserve(el); }
        // jumped straight past it (anchor link, fast fling): show the real figure
        else if (entry.boundingClientRect.top < 0) { el.textContent = el.getAttribute("data-count"); cio.unobserve(el); }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) {
      // single digits counting up from zero look silly — only animate real counts
      if ((parseInt(el.getAttribute("data-count"), 10) || 0) < 10) return;
      if (el.getBoundingClientRect().top > window.innerHeight) el.textContent = "0";
      cio.observe(el);
    });
  }

  /* ---------------------------------------------------- FAQ accordion --- */
  /* Opens to the answer's real height, then lets it size itself (max-height:none)
     so rotating a phone or zooming never clips the text. If the opened answer
     ends up under the sticky call bar, it scrolls just enough to show it. */
  function stickyBarHeight() {
    var bar = document.querySelector(".sticky-cta");
    if (!bar || window.getComputedStyle(bar).display === "none") return 0;
    return bar.getBoundingClientRect().height;
  }
  function closePanel(panel) {
    if (!panel) return;
    panel.style.maxHeight = panel.scrollHeight + "px";        // from "none" to a number...
    void panel.offsetHeight;                                   // (commit it)
    panel.style.maxHeight = "0px";                             // ...then animate shut
  }
  function openPanel(panel, btn) {
    if (!panel) return;
    panel.style.maxHeight = panel.scrollHeight + 24 + "px";
    var done = false;
    function settle() {
      if (done) return; done = true;
      if (btn.getAttribute("aria-expanded") === "true") panel.style.maxHeight = "none";
      var r = panel.getBoundingClientRect(), limit = window.innerHeight - stickyBarHeight() - 12;
      if (r.bottom > limit) {
        var by = Math.min(r.bottom - limit, r.top - 90);      // never hide the question itself
        if (by > 0) window.scrollBy({ top: by, behavior: reduceMotion ? "auto" : "smooth" });
      }
    }
    panel.addEventListener("transitionend", settle, { once: true });
    setTimeout(settle, 500);
  }
  document.querySelectorAll(".faq-q").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var expanded = btn.getAttribute("aria-expanded") === "true";
      var panel = document.getElementById(btn.getAttribute("aria-controls"));
      // close siblings in the same list for a tidy accordion
      var scope = btn.closest(".faq-list, .faq, .wrap-narrow") || document;
      scope.querySelectorAll(".faq-q[aria-expanded='true']").forEach(function (other) {
        if (other !== btn) {
          other.setAttribute("aria-expanded", "false");
          closePanel(document.getElementById(other.getAttribute("aria-controls")));
        }
      });
      btn.setAttribute("aria-expanded", String(!expanded));
      if (expanded) closePanel(panel); else openPanel(panel, btn);
    });
  });

  /* ------------------------------------------------ tap-to-open tooltips --- */
  /* Desktop keeps the CSS hover bubble. On touch screens a tap opens one bubble,
     kept inside the screen edges, and a tap anywhere else (or a scroll) closes it. */
  var tips = [].slice.call(document.querySelectorAll(".tip[data-tip]"));
  if (tips.length) {
    var pop = null, popFor = null, popY = 0;
    var touchy = window.matchMedia("(hover: none)").matches;
    tips.forEach(function (t) {
      t.setAttribute("tabindex", "0");
      t.setAttribute("role", "button");
      t.setAttribute("aria-label", t.textContent.trim() + ": " + t.getAttribute("data-tip"));
    });
    var hideTip = function () {
      if (!pop) return;
      var old = pop; pop = null; popFor = null;
      old.classList.remove("is-in");
      setTimeout(function () { old.remove(); }, 220);
    };
    var showTip = function (t) {
      if (popFor === t) { hideTip(); return; }
      hideTip();
      pop = document.createElement("div");
      pop.className = "tip-pop"; pop.setAttribute("role", "tooltip");
      pop.textContent = t.getAttribute("data-tip");
      document.body.appendChild(pop);
      popFor = t; popY = window.scrollY;
      var r = t.getBoundingClientRect(), pw = pop.offsetWidth, ph = pop.offsetHeight;
      var vw = document.documentElement.clientWidth, head = 84;
      var left = Math.max(12, Math.min(r.left + r.width / 2 - pw / 2, vw - pw - 12));
      var side = r.top - ph - 12 > head ? "top" : "bottom";
      var top = side === "top" ? r.top - ph - 10 : r.bottom + 10;
      pop.style.left = left + window.scrollX + "px";
      pop.style.top = top + window.scrollY + "px";
      pop.style.setProperty("--arrow-x", Math.max(12, Math.min(r.left + r.width / 2 - left, pw - 12)) + "px");
      pop.setAttribute("data-side", side);
      requestAnimationFrame(function () { if (pop) pop.classList.add("is-in"); });
    };
    document.addEventListener("click", function (e) {
      var t = e.target.closest && e.target.closest(".tip[data-tip]");
      if (t && touchy) { e.preventDefault(); showTip(t); return; }
      if (!t) hideTip();
    });
    document.addEventListener("keydown", function (e) {
      var t = document.activeElement;
      if ((e.key === "Enter" || e.key === " ") && t && t.matches && t.matches(".tip[data-tip]") && touchy) { e.preventDefault(); showTip(t); }
      if (e.key === "Escape") hideTip();
    });
    window.addEventListener("scroll", function () { if (pop && Math.abs(window.scrollY - popY) > 40) hideTip(); }, { passive: true });
    window.addEventListener("resize", hideTip);
  }

  /* ------------------------------------------------- testimonial loop --- */
  var track = document.querySelector(".marquee-track");
  if (track) {
    track.innerHTML += track.innerHTML; // duplicate content for a seamless -50% loop
  }

  /* -------------------------------------------- quote form validation --- */
  document.querySelectorAll(".quote-form").forEach(function (form) {
    function validateField(input) {
      var field = input.closest(".qf-field");
      if (!field) return true;
      var ok = input.checkValidity();
      field.classList.toggle("invalid", !ok);
      return ok;
    }
    form.querySelectorAll("input, textarea").forEach(function (input) {
      input.addEventListener("blur", function () { validateField(input); });
      input.addEventListener("input", function () {
        if (input.closest(".qf-field").classList.contains("invalid")) validateField(input);
      });
    });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var allOk = true;
      form.querySelectorAll("input[required], textarea[required]").forEach(function (input) {
        if (!validateField(input)) allOk = false;
      });
      if (!allOk) {
        var firstBad = form.querySelector(".qf-field.invalid input, .qf-field.invalid textarea");
        if (firstBad) firstBad.focus();
        return;
      }
      // NOTE: when the GHL form id is set in build.py this native form is
      // replaced by the GHL inline embed and this handler never runs.
      // Set the GHL form redirect to /thank-you for conversion tracking.
      window.location.href = form.getAttribute("data-redirect") || "/thank-you";
    });
  });

  /* ---------------------------------------------------- cookie consent --- */
  var bar = document.querySelector(".cookie-bar");
  function store(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function read(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }

  /* --- Google tag (Ads + GA4) loads in <head> under Consent Mode: it sets no
     cookies until the visitor accepts, so conversions still count (modelled)
     for visitors who ignore or decline the banner. --- */
  function gtagSafe() { if (typeof window.gtag === "function") window.gtag.apply(null, arguments); }

  /* thank-you page → lead conversion (GA4 + Google Ads) */
  if ((document.body.getAttribute("data-page") || "") === "thank-you.html") {
    gtagSafe("event", "generate_lead", { currency: "AUD" });
    if (window.FSE_AW_LEAD) gtagSafe("event", "conversion", { send_to: window.FSE_AW_LEAD, value: 1.0, currency: "AUD" });
  }

  /* GHL inline form shows its own thank-you message (no redirect), so count the
     lead when the form iframe reports the submission ("set-sticky-contacts"). */
  var ghlLeadSent = false;
  window.addEventListener("message", function (e) {
    if (ghlLeadSent || !/(leadconnectorhq|msgsndr)\.com$/.test((e.origin || "").replace(/:\d+$/, ""))) return;
    if (!Array.isArray(e.data) || e.data[0] !== "set-sticky-contacts") return;
    ghlLeadSent = true;
    /* 14 Nov 2026: the message carries the new contact (email, phone, name, postcode, id).
       Pass them as user_data for Google Ads enhanced conversions (iPhone clicks often hide
       the click ID) and use the GHL contact id as transaction_id so a lead counts once.
       gtag only uses user_data when the visitor has accepted cookies (ad_user_data). */
    var c = {};
    try { c = JSON.parse(e.data[2] || "{}") || {}; } catch (x) { c = {}; }
    var ud = {}, em = String(c.email || "").trim().toLowerCase(), ph = String(c.phone || "").replace(/[^\d+]/g, "");
    if (/^0[2-478]\d{8}$/.test(ph)) ph = "+61" + ph.slice(1); else if (/^61\d{9}$/.test(ph)) ph = "+" + ph;
    if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(em)) ud.email = em;
    if (/^\+\d{9,15}$/.test(ph)) ud.phone_number = ph;
    if (c.first_name || c.last_name) ud.address = { first_name: String(c.first_name || "").trim().toLowerCase(), last_name: String(c.last_name || "").trim().toLowerCase(), postal_code: String(c.postal_code || "").trim(), country: "AU" };
    if (ud.email || ud.phone_number || ud.address) gtagSafe("set", "user_data", ud);
    var tid = String(c.id || e.data[4] || "");
    gtagSafe("event", "generate_lead", { currency: "AUD", form: "ghl_inline" });
    if (window.FSE_AW_LEAD) {
      var cv = { send_to: window.FSE_AW_LEAD, value: 1.0, currency: "AUD" };
      if (tid) cv.transaction_id = tid;
      gtagSafe("event", "conversion", cv);
    }
  });

  /* phone number taps/clicks → call conversion (GA4 + Google Ads) */
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest('a[href^="tel:"]');
    if (!a) return;
    gtagSafe("event", "phone_click", { link_url: a.getAttribute("href") });
    if (window.FSE_AW_CALL) gtagSafe("event", "conversion", { send_to: window.FSE_AW_CALL, value: 1.0, currency: "AUD" });
  });

  var loaded = false;
  function loadTracking() {
    if (loaded) return;                      // never double-load
    loaded = true;
    gtagSafe("consent", "update", {
      ad_storage: "granted", analytics_storage: "granted",
      ad_user_data: "granted", ad_personalization: "granted"
    });
    /* --- GoHighLevel external tracking (lead source attribution) --- */
    if (window.FSE_GHL_TRACK) {
      var g = document.createElement("script");
      g.src = "https://link.msgsndr.com/js/external-tracking.js";
      g.setAttribute("data-tracking-id", window.FSE_GHL_TRACK);
      document.body.appendChild(g);
    }
  }

  /* declining clears anything a previous visit may have set */
  function clearTrackingCookies() {
    try {
      document.cookie.split(";").forEach(function (c) {
        var name = c.split("=")[0].trim();
        if (/^(_ga|_gid|_gcl|__ptq|_fbp)/.test(name)) {
          document.cookie = name + "=; Max-Age=0; path=/";
          document.cookie = name + "=; Max-Age=0; path=/; domain=." + location.hostname.replace(/^www\./, "");
        }
      });
    } catch (e) {}
  }

  function toast(msg) {
    var t = document.createElement("div");
    t.className = "cookie-toast";
    t.setAttribute("role", "status");
    t.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 13 4 4L19 7"/></svg><span></span>';
    t.querySelector("span").textContent = msg;
    document.body.appendChild(t);
    requestAnimationFrame(function () { t.classList.add("is-in"); });
    setTimeout(function () {
      t.classList.remove("is-in");
      setTimeout(function () { t.remove(); }, 400);
    }, 2600);
  }

  function dismissBar() {
    if (!bar) return;
    bar.classList.remove("is-in");
    bar.classList.add("is-out");
    var done = false;
    function finish() { if (done) return; done = true; bar.hidden = true; }
    bar.addEventListener("transitionend", finish, { once: true });
    setTimeout(finish, 500);                 // fallback if transitionend never fires
  }

  var consent = read("fse-consent");
  if (consent === "yes") {
    loadTracking();
  } else if (bar && consent !== "no") {
    // shown after the page has painted, so the banner never competes with the
    // hero for the browser's "largest paint" measurement
    var barShown = false;
    var showBar = function () {
      if (barShown) return; barShown = true;
      bar.hidden = false;
      requestAnimationFrame(function () { bar.classList.add("is-in"); });
    };
    if (document.readyState === "complete") setTimeout(showBar, 1200);
    else window.addEventListener("load", function () { setTimeout(showBar, 1200); });
    setTimeout(showBar, 6000);   // a slow third-party iframe can hold "load" back
    bar.addEventListener("click", function (e) {
      var b = e.target.closest("[data-cookie]");
      if (!b) return;
      e.preventDefault();
      var yes = b.getAttribute("data-cookie") === "accept";
      store("fse-consent", yes ? "yes" : "no");
      dismissBar();
      if (yes) { loadTracking(); toast("Thanks — analytics on."); }
      else { clearTrackingCookies(); toast("No worries — analytics off."); }
    });
  }

  /* The landing hero animates in with CSS (see site.css, "heroIn"); nothing
     here has to run before it can paint. */
})();
