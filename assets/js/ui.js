// Small interaction details shared by the home pages and the case studies.
(function () {
  // iOS Safari only applies :active styles when the page listens for touchstart.
  document.addEventListener("touchstart", function () {}, { passive: true });

  // Phone nav: the row fades at its right edge to hint at more links; drop the fade at the end.
  var row = document.querySelector(".nav-links");
  if (row) {
    var updateFade = function () {
      row.classList.toggle("at-end", row.scrollLeft + row.clientWidth >= row.scrollWidth - 1);
    };
    row.addEventListener("scroll", updateFade, { passive: true });
    window.addEventListener("resize", updateFade);
    updateFade();
  }

  // Copy-email buttons: the label swaps to "Copied ✓" for 1.5s. If the clipboard is
  // unavailable nothing changes, and the mailto link beside it still works.
  document.querySelectorAll(".btn-copy").forEach(function (btn) {
    var idle = btn.querySelector(".copy-idle");
    var done = btn.querySelector(".copy-done");
    var timer = null;
    function setCopied(on) {
      btn.classList.toggle("is-copied", on);
      idle.setAttribute("aria-hidden", on ? "true" : "false");
      done.setAttribute("aria-hidden", on ? "false" : "true");
    }
    btn.addEventListener("click", function () {
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(btn.dataset.copy).then(function () {
        setCopied(true);
        clearTimeout(timer);
        timer = setTimeout(function () { setCopied(false); }, 1500);
      }, function () { /* clipboard refused: leave the label as it is */ });
    });
  });

  // Figure lightbox (case studies). Only with a mouse: on touch screens the plain link to the
  // PNG opens the browser's own image viewer, where pinch-zoom works better than any overlay.
  var figures = document.querySelectorAll(".fig-zoom");
  var finePointer = window.matchMedia("(hover: hover) and (pointer: fine)");
  if (!figures.length || typeof HTMLDialogElement !== "function") return;

  var dialog = null;
  var img = null;

  function build() {
    dialog = document.createElement("dialog");
    dialog.className = "lightbox";
    dialog.setAttribute("aria-label", "Enlarged figure");
    var close = document.createElement("button");
    close.type = "button";
    close.className = "lightbox-close toggle";
    close.setAttribute("aria-label", "Close");
    close.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';
    img = document.createElement("img");
    dialog.appendChild(close);
    dialog.appendChild(img);
    document.body.appendChild(dialog);
    // Any click closes it: the image, the backdrop or the button.
    dialog.addEventListener("click", hide);
    dialog.addEventListener("cancel", function (event) { event.preventDefault(); hide(); });
  }

  function hide() {
    if (!dialog.open || dialog.classList.contains("is-leaving")) return;
    dialog.classList.add("is-leaving");
    var finish = function () {
      if (!dialog.classList.contains("is-leaving")) return;
      dialog.removeEventListener("transitionend", onEnd);
      dialog.classList.remove("is-leaving");
      dialog.close();
    };
    // transitionend bubbles: ignore the close button's own press transition.
    var onEnd = function (event) { if (event.target === dialog) finish(); };
    dialog.addEventListener("transitionend", onEnd);
    setTimeout(finish, 250);
  }

  // Grow from (and shrink back to) the clicked thumbnail: transform-origin at its centre,
  // in the dialog's own coordinates. Set before the first frame, so the entrance uses it.
  function open(link) {
    var thumb = link.getBoundingClientRect();
    dialog.classList.remove("is-leaving");
    dialog.style.transformOrigin = "";
    dialog.showModal();
    var box = dialog.getBoundingClientRect();
    var x = thumb.left + thumb.width / 2 - box.left;
    var y = thumb.top + thumb.height / 2 - box.top;
    dialog.style.transformOrigin = x + "px " + y + "px";
  }

  figures.forEach(function (link) {
    link.addEventListener("click", function (event) {
      if (!finePointer.matches || event.metaKey || event.ctrlKey || event.shiftKey || event.button !== 0) return;
      event.preventDefault();
      if (!dialog) build();
      var source = link.querySelector("img");
      img.alt = source ? source.alt : "";
      img.src = link.href;
      // Size the dialog from the loaded image so the origin is measured correctly.
      if (img.complete && img.naturalWidth) open(link);
      else img.decode().then(function () { open(link); }, function () { open(link); });
    });
  });
})();
