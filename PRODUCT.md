# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: recruiters and hiring managers filling Data Scientist roles (permanent or fixed-term) in Paris / Île-de-France, in pharma, materials, energy or environment. They skim fast on desktop or phone, confirm role, location, availability and contact, then open one case study to judge rigor.

Secondary (confirmed by the copy, not weighted equally): technical readers who follow a case study into the code.

## Product Purpose

Personal portfolio of Sathapana Chawananon. It gets an interview: within one screen a visitor should understand "a physical chemist turned data scientist", someone whose habit of justified parameters and quantified uncertainty now drives interpretable, calibrated ML. Success is a recruiter who can find role, location and contact without hunting, and who leaves with proof from a case study.

## Positioning

Years of fitting physics-based models to large, noisy measurement datasets (laser and synchrotron spectroscopy, CNRS and Sorbonne) carried into machine learning: white-box detectors, calibrated predictions, pre-registered evaluations, honest intervals. Few data-science candidates can show the same evidential standard in published case studies with every number traceable.

## Operating Context

- Visitors arrive from LinkedIn, job applications, ATS links and shared link previews.
- Bilingual: English (`index.html`) and French (`fr/index.html`), identical structure; French browsers are redirected to `fr/`.
- Case studies (`projects/<slug>/`) are English only and carry many figures that open full size.
- Recruiters often want a CV file; the site should be able to produce a CV from its own content (print-ready CV layout, saved as PDF from the browser), so the CV never drifts from the portfolio.

## Capabilities and Constraints

- Static site on GitHub Pages, no build step. Content stays in static HTML so search engines, ATS and link previews read it without JavaScript.
- Google Analytics loads only after consent (`assets/js/consent.js`, EN/FR banner, footer "Cookies" button).
- Each page needs favicon, Open Graph tags with its own 1200×630 preview image, and a `sitemap.xml` entry.
- `404.html` uses root-absolute URLs.
- Project cards and case-study tops summarise work as Problem / Solution / Impact; Impact lines carry only numbers published in the case study or its repository.
- Theme toggle (light/dark) and language toggle exist today.

## Brand Commitments

- Name: Sathapana Chawananon. Title: Data Scientist, PhD in Physical Chemistry.
- Voice: plain, precise, understated; claims are measured and qualified ("It reduces risk; it doesn't make money.").
- The scientific background (spectroscopy, physical chemistry) is part of the identity and must stay visible.

## Evidence on Hand

- Four projects: reliability-lab (PyPI library), greenhouse anomaly detection (case study, 17 figures), penny-stock crash hazard (case study, 7 figures), Hora Horoscope (hobby demo).
- Experience: DILA (AI developer, work-study, 2025–present), CNRS postdoc, MONARIS / Sorbonne PhD, earlier research in Vancouver, Warsaw, Copenhagen.
- Education: Loira Data Scientist RNCP 7 (in progress), PhD, MSc, BSc, DUT.
- No portrait photo, testimonials, employer logos or press in the repo. Do not invent them.

## Product Principles

1. Scannable first: role, location, availability and contact are never more than one glance away.
2. Show the evidence: numbers, figures and methods carry the case, not adjectives.
3. One source of truth: the CV is generated from the portfolio's content, never maintained separately.
4. Bilingual parity: anything added in English exists in French on the homepage.
5. Not a template: the site should read as this person's, not as a generic developer portfolio.

## Accessibility & Inclusion

Static, semantic HTML; keyboard reachable; reduced-motion respected; readable in print.
