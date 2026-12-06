// Page content is static HTML: English in index.html, French in fr/index.html.
// This script handles the theme, the language preference, the nav highlight, the year,
// the CV (the page's print stylesheet turns it into a CV) and Fig. 1's line list.
const storage = {
  get(key) { try { return localStorage.getItem(key); } catch (e) { return null; } },
  set(key, value) { try { localStorage.setItem(key, value); } catch (e) { /* storage unavailable */ } }
};

function currentTheme() {
  // Light (the printed plate) unless the visitor chose the dark negative plate.
  return document.documentElement.dataset.theme === "dark" ? "dark" : "light";
}

// On phones the nav links scroll sideways in one row: keep the active one in view.
function revealInRow(link) {
  const row = link.closest(".nav-links");
  if (row.scrollWidth <= row.clientWidth) return;
  const r = row.getBoundingClientRect();
  const l = link.getBoundingClientRect();
  if (l.left >= r.left && l.right <= r.right - 24) return;
  const smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  row.scrollBy({ left: l.left - r.left - 16, behavior: smooth ? "smooth" : "auto" });
}

function initNavHighlight() {
  const links = [...document.querySelectorAll(".nav-links a")];
  const byId = new Map(links.map(a => [a.getAttribute("href").slice(1), a]));
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      links.forEach(a => a.classList.remove("active"));
      const link = byId.get(entry.target.id);
      if (link) { link.classList.add("active"); revealInRow(link); }
    });
  }, { rootMargin: "-40% 0px -55% 0px" });
  byId.forEach((_, id) => {
    const section = document.getElementById(id);
    if (section) observer.observe(section);
  });
}

// Fig. 1: hovering or focusing an entry of the line list fills its component under the
// envelope, and hovering a component lights its entry. Pure decoration of the static figure.
function initLineList() {
  const svgs = [...document.querySelectorAll(".spectrum")]; // wide and phone versions
  const list = document.querySelector(".lines");
  if (!svgs.length || !list) return;
  const select = n => {
    svgs.forEach(svg => {
      svg.classList.toggle("focus", n != null);
      svg.querySelectorAll("[data-n]").forEach(el => el.classList.toggle("on", el.dataset.n === n));
    });
    list.querySelectorAll("a").forEach(a => a.classList.toggle("on", a.dataset.n === n));
  };
  list.querySelectorAll("a").forEach(a => {
    a.addEventListener("pointerenter", () => select(a.dataset.n));
    a.addEventListener("focus", () => select(a.dataset.n));
    a.addEventListener("pointerleave", () => select(null));
    a.addEventListener("blur", () => select(null));
  });
  svgs.forEach(svg => svg.querySelectorAll(".asg").forEach(g => {
    g.addEventListener("pointerenter", () => select(g.dataset.n));
    g.addEventListener("pointerleave", () => select(null));
  }));
}

// CV: the print stylesheet lays the page out as a CV; name the PDF after it.
function initCv() {
  const printBtns = document.querySelectorAll("[data-print]");
  if (!printBtns.length) return;
  const title = document.title;
  const cvTitle = document.documentElement.lang === "fr" ? "CV Sathapana Chawananon" : "Sathapana Chawananon CV";
  window.addEventListener("beforeprint", () => { document.title = cvTitle; });
  window.addEventListener("afterprint", () => { document.title = title; });
  printBtns.forEach(btn => btn.addEventListener("click", () => window.print()));
}

// The toggle is a plain link to the other language's page; remember the choice so index.html can redirect.
const langToggle = document.getElementById("lang-toggle");
if (langToggle) {
  langToggle.addEventListener("click", event => {
    storage.set("lang", event.currentTarget.hreflang);
  });
}

const themeToggle = document.getElementById("theme-toggle");
if (themeToggle) {
  themeToggle.addEventListener("click", () => {
    const next = currentTheme() === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
    storage.set("theme", next);
  });
}

document.getElementById("year").textContent = new Date().getFullYear();
initNavHighlight();
initLineList();
initCv();
