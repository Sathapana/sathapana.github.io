---
version: 1
slug: "index-html"
primary_target: "index.html"
related_targets: ["fr/index.html","projects/greenhouse-anomaly-detection/index.html","projects/penny-stock-survival/index.html","404.html"]
---

# Portfolio (homepage EN/FR, case studies, 404)

Scope: whole site. Mode: Experience. Audience: recruiters and hiring managers for Data Scientist roles in Paris; they skim, then open one case study. Success: role, location, contact and a CV within one glance; the "physical chemist turned data scientist" story understood from the first screen. Must keep: all copy and numbers, EN/FR parity, static HTML, consent, figure zoom, copy-email. New: the page prints as a CV (print stylesheet + "Save CV as PDF" action), so the CV never drifts from the site. Avoid: generic template look; anything that slows a recruiter's scan.

## Direction contract

THESIS: The portfolio is a printed atlas of spectra. Each section is a plate with its folio, each result an assigned line with its value. It refuses the developer-portfolio default: dark terminal, prompt glyphs, rows of chip-laden cards.

OWN-WORLD: Bright coated white paper, black ink, one spectrum blue (#2a4d8f) for measured traces, one assignment red (#c8102e) for ticks and labels. Libre Franklin heavy for display and labels, a text serif for reading. Thin black rules, ruled tables, folios, figure captions "Fig. n". Dark theme is the negative plate: black glass, white lines.

STORY: The visitor reads the name and role, sees the career laid out as one spectrum (bands are positions, width is duration; lines are degrees), understands chemistry led into data science, opens a project plate with a real figure and measured results, then emails or prints the CV.

FIRST VIEWPORT: Running head (folio left, nav + Print CV + FR + theme right) over a 2px rule. Name at display scale, role line, one-sentence pitch, contact actions (Email primary, Copy, LinkedIn, GitHub, CV). Below, full container width: Fig. 1, the career spectrum with red assignment ticks and labels, axis 2017–2027, caption stating the encoding.

FORM: Atlas Plate, IMPECCABLE'S PICK (my rank 1 of 7; roll assigned rank 7, user chose the pick). seed:7acd59d3a5b5da07. Signature interaction: spectrum bands and the line list cross-highlight on hover/focus; the spectrum traces once per session.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
