# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: recruiters and hiring managers filling Data Scientist and Applied AI / LLM Engineer roles (permanent or fixed-term) in Paris / Île-de-France, in pharma, materials, energy, environment, or regulated technical domains. They skim fast on desktop or phone, confirm role, location and contact (availability kept undated), then open one case study to judge rigor.

Secondary (confirmed by the copy, not weighted equally): technical readers who follow a case study into the code.

## Product Purpose

Personal portfolio of Sathapana Chawananon. It gets an interview: within one screen a visitor should understand "a physical chemist turned data scientist and applied AI engineer", someone whose habit of justified parameters and quantified uncertainty now drives interpretable ML and grounded, measurable, frugal LLM systems. Success is a recruiter who can find role, location and contact without hunting, and who leaves with proof from a case study.

## Positioning

Years of fitting physics-based models to large, noisy measurement datasets (laser and synchrotron spectroscopy, CNRS and Sorbonne) carried into machine learning: white-box detectors, calibrated predictions, pre-registered evaluations, honest intervals. Few data-science candidates can show the same evidential standard in published case studies with every number traceable.

## Operating Context

- Visitors arrive from LinkedIn, job applications, ATS links and shared link previews.
- Bilingual: English (`index.html`) and French (`fr/index.html`), identical structure; French browsers are redirected to `fr/`.
- Case studies (`projects/<slug>/`) are English only and carry many figures that open full size.
- Recruiters often want a CV file; the site should be able to produce a CV from its own content (print-ready CV layout, printed to `assets/cv/*.pdf` by `tools/build_cv.py`), so the CV never drifts from the portfolio.

## Capabilities and Constraints

- Static site on GitHub Pages, no build step. Content stays in static HTML so search engines, ATS and link previews read it without JavaScript.
- Google Analytics loads only after consent (`assets/js/consent.js`, EN/FR banner, footer "Cookies" button).
- Each page needs favicon, Open Graph tags with its own 1200×630 preview image, and a `sitemap.xml` entry.
- `404.html` uses root-absolute URLs.
- Project cards and case-study tops summarise work as Problem / Solution / Impact; Impact lines carry only numbers published in the case study or its repository.
- Theme toggle (light/dark) and language toggle exist today.

## Brand Commitments

- Name: Sathapana Chawananon. Title: Data Scientist & Applied AI Engineer, PhD in Physical Chemistry.
- Voice: plain, precise, understated; claims are measured and qualified ("It reduces risk; it doesn't make money.").
- The scientific background (spectroscopy, physical chemistry) is part of the identity and must stay visible.

## Evidence on Hand

- Seven projects across two surfaces:
  - Homepage (`index.html` / `fr/index.html`, Plate III "Selected projects"): shows only the 6 flagships (which also print in the A4 CV), in this order: reliability-lab (PyPI library, docs site and Hugging Face Space; dedicated case study page planned as a follow-up), gridcast / french-power-grid-mlops (day-ahead probabilistic electricity-demand forecast for France and its 12 regions with calibrated 90% bands, alerting and a Level 3 monitoring loop, run as an MLOps service on RTE open data; live since December 2026; links lead with the static dashboard on a Hugging Face Space, then the Streamlit app, code and model; the figure is the served model re-run on 11 Dec 2026 with inputs as known at issue time, a hard day shown as-is; replace it with a live week once one exists), thailand-pm25-ops (hourly PM2.5 forecasting loop for seven Thai cities on Thai PCD station data: dual-gate drift, conformal intervals, GitHub Actions scoring; card is figureless via `.entry.solo`, copy carries loop/config facts only — no accuracy metric, no case study), greenhouse anomaly detection (case study, 17 figures), penny-stock crash hazard (case study, 8 figures), Mini Tutor (live product at `www.mini-tutor.com` since December 2026: a hub plus two Thai-language learning apps, SunnySpell and Mama Math, shown as one project; the repositories are private, so there is no code link; the card carries no payment, pricing, revenue or user-count information, by the owner's choice), with a footer link to the full catalog.
  - Homepage Plate IV "Explainer videos" (EN/FR): the YouTube channel Perpetually Perplexing (statistics, probability and machine learning worked through by hand; videos in English), shown as three linked thumbnails self-hosted in `assets/img/videos/` (no YouTube embed, so nothing third-party loads before a click): Krippendorff's alpha (Beyond Chance, Ep 1, ties to reliability-lab) and the "What Does 'Close' Mean?" series (Ep 1–2). Its foot links the channel, the Hugging Face profile (`huggingface.co/SathapanaC`) and the Streamlit profile (`share.streamlit.io/user/sathapana`). Hidden in print. When a new episode ships, add its thumbnail and swap out the oldest.
  - Projects archive (`projects/index.html` / `fr/projects/index.html`): displays all 7 projects split into Plate I "Selected work" (6 flagships) and Plate II "Side project & live AI demo" (Hora Horoscope).
- Experience: DILA (AI developer, work-study, July 2025 – November 2026: agentic RAG & tool-calling over public legal data with LangChain/LangGraph, EcoLogits energy/carbon tracing), CNRS postdoc, MONARIS / Sorbonne PhD, earlier research in Vancouver, Warsaw, Copenhagen.
- Education & publications: Loira Data Scientist RNCP 7 (in progress), PhD, MSc, BSc, DUT; peer-reviewed spectroscopy publications indexed on HAL Open Archive (`The Journal of Chemical Physics`, `Molecules`).
- No portrait photo, testimonials, employer logos or press in the repo. Do not invent them.

## Product Principles

1. Scannable first: role, location, availability and contact are never more than one glance away.
2. Show the evidence: numbers, figures and methods carry the case, not adjectives.
3. One source of truth: the CV is generated from the portfolio's content, never maintained separately.
4. Bilingual parity: anything added in English exists in French on the homepage.
5. Not a template: the site should read as this person's, not as a generic developer portfolio.

## Accessibility & Inclusion

Static, semantic HTML; keyboard reachable; reduced-motion respected; readable in print.
