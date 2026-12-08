(function () {
  "use strict";

  var root = document.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---- reveal on scroll ---- */
  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var revealer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in");
          revealer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    revealEls.forEach(function (el) { revealer.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---- highlight the nav link of the section in view ---- */
  var links = {};
  document.querySelectorAll("[data-link]").forEach(function (a) { links[a.dataset.link] = a; });
  var sections = ["top", "about", "education", "projects", "experience", "contact"]
    .map(function (id) { return document.getElementById(id); })
    .filter(Boolean);

  if ("IntersectionObserver" in window) {
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        Object.keys(links).forEach(function (key) { links[key].classList.remove("active"); });
        var link = links[entry.target.id];
        if (link) link.classList.add("active");
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    sections.forEach(function (s) { spy.observe(s); });
  }

  /* ---- scroll progress (XP bar) and parallax variable ---- */
  var ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    window.requestAnimationFrame(function () {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      var y = window.scrollY || window.pageYOffset;
      root.style.setProperty("--progress", max > 0 ? Math.min(1, y / max).toFixed(4) : 0);
      if (!reduce) root.style.setProperty("--scroll", y);
      ticking = false;
    });
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();

  /* ---- a little tilt on the portrait frame (mouse only) ---- */
  var frame = document.querySelector("[data-tilt]");
  var fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  if (frame && fine && !reduce) {
    var area = frame.closest(".hero");
    area.addEventListener("pointermove", function (event) {
      var rect = frame.getBoundingClientRect();
      var x = (event.clientX - (rect.left + rect.width / 2)) / window.innerWidth;
      var y = (event.clientY - (rect.top + rect.height / 2)) / window.innerHeight;
      frame.style.transform = "perspective(900px) rotateY(" + (x * 10).toFixed(2) + "deg) rotateX(" + (-y * 8).toFixed(2) + "deg)";
    });
    area.addEventListener("pointerleave", function () {
      frame.style.transform = "";
    });
  }
})();
