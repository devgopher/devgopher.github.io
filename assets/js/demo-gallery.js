(function () {
  var root = document.querySelector("[data-demo]");
  if (!root) return;

  var template = root.getAttribute("data-status") || "{current} / {total}";
  var tabs = Array.prototype.slice.call(root.querySelectorAll("[data-demo-platform]"));
  var panels = Array.prototype.slice.call(root.querySelectorAll("[data-demo-panel]"));

  function formatStatus(current, total) {
    return template
      .replace(/#current#/g, String(current))
      .replace(/#total#/g, String(total));
  }

  function slidesOf(panel) {
    return Array.prototype.slice.call(panel.querySelectorAll(".demo-slide"));
  }

  function indexOf(panel) {
    var n = parseInt(panel.getAttribute("data-index") || "0", 10);
    return isNaN(n) ? 0 : n;
  }

  function setIndex(panel, index, animate) {
    var slides = slidesOf(panel);
    var total = slides.length;
    if (!total) return;
    if (index < 0) index = 0;
    if (index > total - 1) index = total - 1;
    panel.setAttribute("data-index", String(index));

    var track = panel.querySelector(".demo-track");
    var viewport = panel.querySelector(".demo-viewport");
    if (track && viewport) {
      var width = viewport.getBoundingClientRect().width;
      if (!animate) track.style.transition = "none";
      track.style.transform = "translate3d(" + -index * width + "px,0,0)";
      if (!animate) {
        track.getBoundingClientRect();
        track.style.transition = "";
      }
    }

    var prev = panel.querySelector(".demo-prev");
    var next = panel.querySelector(".demo-next");
    if (prev) prev.disabled = index === 0;
    if (next) next.disabled = index === total - 1;

    var dots = panel.querySelectorAll(".demo-dot");
    for (var i = 0; i < dots.length; i++) {
      var on = i === index;
      dots[i].classList.toggle("is-active", on);
      if (on) dots[i].setAttribute("aria-current", "true");
      else dots[i].removeAttribute("aria-current");
      dots[i].setAttribute("aria-label", formatStatus(i + 1, total));
    }

    var status = panel.querySelector(".demo-status");
    if (status) status.textContent = formatStatus(index + 1, total);
  }

  function showPlatform(id) {
    for (var i = 0; i < tabs.length; i++) {
      var on = tabs[i].getAttribute("data-demo-platform") === id;
      tabs[i].classList.toggle("is-active", on);
      tabs[i].setAttribute("aria-selected", on ? "true" : "false");
      tabs[i].tabIndex = on ? 0 : -1;
    }
    for (var j = 0; j < panels.length; j++) {
      var active = panels[j].getAttribute("data-demo-panel") === id;
      panels[j].hidden = !active;
      if (active) setIndex(panels[j], indexOf(panels[j]), false);
    }
  }

  function bindPanel(panel) {
    var viewport = panel.querySelector(".demo-viewport");
    var track = panel.querySelector(".demo-track");
    var total = slidesOf(panel).length;
    if (!viewport || !track || total < 1) return;

    var drag = null;
    var wheelLock = 0;

    viewport.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight") {
        setIndex(panel, indexOf(panel) + 1, true);
        e.preventDefault();
      } else if (e.key === "ArrowLeft") {
        setIndex(panel, indexOf(panel) - 1, true);
        e.preventDefault();
      }
    });

    viewport.addEventListener("pointerdown", function (e) {
      if (total < 2) return;
      if (e.pointerType === "mouse" && e.button !== 0) return;
      drag = {
        id: e.pointerId,
        x: e.clientX,
        width: viewport.getBoundingClientRect().width,
        index: indexOf(panel)
      };
      track.style.transition = "none";
      viewport.classList.add("is-dragging");
      if (viewport.setPointerCapture) viewport.setPointerCapture(e.pointerId);
    });

    viewport.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== drag.id) return;
      var dx = e.clientX - drag.x;
      var atStart = drag.index === 0 && dx > 0;
      var atEnd = drag.index === total - 1 && dx < 0;
      var shift = atStart || atEnd ? dx * 0.35 : dx;
      track.style.transform =
        "translate3d(" + (-drag.index * drag.width + shift) + "px,0,0)";
    });

    function endDrag(e) {
      if (!drag || !e || e.pointerId !== drag.id) return;
      var dx = e.clientX - drag.x;
      var index = drag.index;
      var width = drag.width;
      drag = null;
      viewport.classList.remove("is-dragging");
      if (dx <= -Math.max(48, width * 0.12)) index += 1;
      else if (dx >= Math.max(48, width * 0.12)) index -= 1;
      setIndex(panel, index, true);
    }

    viewport.addEventListener("pointerup", endDrag);
    viewport.addEventListener("pointercancel", endDrag);

    viewport.addEventListener(
      "wheel",
      function (e) {
        if (total < 2) return;
        var horizontal = Math.abs(e.deltaX) > Math.abs(e.deltaY);
        var delta = horizontal ? e.deltaX : e.shiftKey ? e.deltaY : 0;
        if (!delta) return;
        e.preventDefault();
        var now = Date.now();
        if (now < wheelLock) return;
        wheelLock = now + 400;
        setIndex(panel, indexOf(panel) + (delta > 0 ? 1 : -1), true);
      },
      { passive: false }
    );

    panel.addEventListener("click", function (e) {
      var node = e.target;
      var dirBtn = null;
      var dotBtn = null;
      while (node && node !== panel) {
        if (!dirBtn && node.getAttribute && node.hasAttribute("data-demo-dir")) dirBtn = node;
        if (!dotBtn && node.getAttribute && node.hasAttribute("data-demo-dot")) dotBtn = node;
        node = node.parentNode;
      }
      if (dirBtn) {
        setIndex(panel, indexOf(panel) + parseInt(dirBtn.getAttribute("data-demo-dir"), 10), true);
      } else if (dotBtn) {
        setIndex(panel, parseInt(dotBtn.getAttribute("data-demo-dot"), 10), true);
      }
    });
  }

  for (var p = 0; p < panels.length; p++) {
    bindPanel(panels[p]);
    setIndex(panels[p], 0, false);
  }

  for (var t = 0; t < tabs.length; t++) {
    tabs[t].addEventListener("click", function (e) {
      showPlatform(e.currentTarget.getAttribute("data-demo-platform"));
    });
  }

  var tablist = root.querySelector(".demo-platforms");
  if (tablist) {
    tablist.addEventListener("keydown", function (e) {
      if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
      var current = 0;
      for (var i = 0; i < tabs.length; i++) {
        if (tabs[i].classList.contains("is-active")) current = i;
      }
      var next = e.key === "ArrowRight" ? current + 1 : current - 1;
      if (next < 0) next = tabs.length - 1;
      if (next >= tabs.length) next = 0;
      showPlatform(tabs[next].getAttribute("data-demo-platform"));
      tabs[next].focus();
      e.preventDefault();
    });
  }

  window.addEventListener("resize", function () {
    for (var i = 0; i < panels.length; i++) {
      if (!panels[i].hidden) setIndex(panels[i], indexOf(panels[i]), false);
    }
  });
})();
