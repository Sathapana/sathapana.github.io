// Small interaction details shared by the home pages and the case studies.
(function () {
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
    var done = function () {
      if (!dialog.classList.contains("is-leaving")) return;
      dialog.classList.remove("is-leaving");
      dialog.close();
    };
    dialog.addEventListener("transitionend", done, { once: true });
    setTimeout(done, 250);
  }

  figures.forEach(function (link) {
    link.addEventListener("click", function (event) {
      if (!finePointer.matches || event.metaKey || event.ctrlKey || event.shiftKey || event.button !== 0) return;
      event.preventDefault();
      if (!dialog) build();
      var source = link.querySelector("img");
      img.src = link.href;
      img.alt = source ? source.alt : "";
      dialog.classList.remove("is-leaving");
      dialog.showModal();
    });
  });
})();
