---
name: Sathapana Chawananon, Portfolio
description: A data-science portfolio set as a printed atlas of spectra; plates, folios, ruled tables, one trace blue and one assignment red.
colors:
  paper: "#ffffff"
  paper-2: "#f3f4f6"
  figure-mat: "#fcfcfa"
  ink: "#111214"
  ink-2: "#4b4f58"
  hair: "#d5d8dd"
  trace: "#2a4d8f"
  trace-soft: "rgba(42, 77, 143, 0.14)"
  red: "#c8102e"
  selection: "rgba(200, 16, 46, 0.16)"
  on-red: "#ffffff"
  negative-paper: "#0b0c0f"
  negative-paper-2: "#17191e"
  negative-ink: "#eceef2"
  negative-ink-2: "#a5aab4"
  negative-hair: "#2c3038"
  negative-trace: "#93b2ff"
  negative-red: "#ff5c70"
  negative-on-red: "#0b0c0f"
typography:
  display:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Arial Narrow, system-ui, sans-serif"
    fontSize: "clamp(2.6rem, 7.2vw, 5.75rem)"
    fontWeight: 800
    lineHeight: 0.98
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Arial Narrow, system-ui, sans-serif"
    fontSize: "clamp(1.9rem, 3.6vw, 2.75rem)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Arial Narrow, system-ui, sans-serif"
    fontSize: "clamp(1.45rem, 2.4vw, 1.9rem)"
    fontWeight: 750
    lineHeight: 1.12
    letterSpacing: "-0.02em"
  lead:
    fontFamily: "Source Serif 4, Georgia, Times New Roman, serif"
    fontSize: "1.25rem"
    fontWeight: 400
    lineHeight: 1.5
  body:
    fontFamily: "Source Serif 4, Georgia, Times New Roman, serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "Libre Franklin, Franklin Gothic Medium, Arial Narrow, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 600
    lineHeight: 1.5
  code:
    fontFamily: "ui-monospace, SFMono-Regular, Cascadia Mono, Consolas, monospace"
    fontSize: "0.84em"
rounded:
  none: "0px"
spacing:
  gutter: "32px"
  gutter-narrow: "20px"
  page: "1200px"
  hairline-gap: "8px"
  column-gap: "56px"
  plate-top: "clamp(56px, 8vw, 104px)"
components:
  act:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "0 16px"
    height: "42px"
  act-hover:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
  act-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.none}"
    padding: "0 16px"
    height: "42px"
  act-primary-hover:
    backgroundColor: "{colors.red}"
    textColor: "{colors.on-red}"
  tool:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0 10px"
    height: "34px"
  btn:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0 14px"
    height: "38px"
  btn-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.none}"
    padding: "0 14px"
    height: "38px"
  btn-primary-hover:
    backgroundColor: "{colors.red}"
    textColor: "{colors.on-red}"
  figure-mat:
    backgroundColor: "{colors.figure-mat}"
    rounded: "{rounded.none}"
    padding: "12px"
---

# Design System: Sathapana Chawananon, Portfolio

## Overview

**Creative North Star: "The Atlas Plate"**

The site is set like a printed atlas of spectra. Bright coated paper, black ink, thin rules. Every section is a numbered plate with its folio ("Plate II" … "Plate VIII"), every figure carries a "Fig. n" caption, and every result is an assigned line with its value. The career itself is drawn as Fig. 1: a single measured spectrum whose bands are positions and whose lines are degrees, with red assignment ticks keyed to a numbered line list beneath it.

Density is that of a reference book: generous top margins between plates, tight ruled rows inside them. Structure comes from rules, not boxes; a 2px ink rule opens a plate or the page, 1px hairlines separate rows, and nothing is rounded. Colour is spent the way a scientific plate spends it: blue only for measured traces and links, red only for assignments, emphasis and the active state. The dark theme is the negative plate (black glass, white lines), not a separate mood. The world was chosen against the developer-portfolio default it replaced (dark terminal, prompt glyphs, rows of chip-laden cards).

Print is a first-class medium: the same page, through its print stylesheet, becomes an A4 CV.

**Key Characteristics:**
- White paper, black ink, one trace blue, one assignment red.
- Heavy Libre Franklin for display and labels; Source Serif 4 for reading.
- Ruled, square-cornered, flat; plates open on a 2px ink rule.
- Plate folios and "Fig. n" captions number the content.
- Dark theme is the negative plate; print is the CV.

## Colors

A two-ink scientific plate: neutral paper and ink carry everything, with one blue and one red that each mean exactly one thing.

### Primary
- **Assignment Red** (`red`): assignment ticks and numbers on Fig. 1, the line-list numerals, the active nav underline, list markers, the focus outline, the "Impact" row label, "now" and "in progress" status, the hover fill of primary actions, the email underline. In the negative plate it becomes `negative-red`.
- **On-Red** (`on-red`): text and icons on a red fill (primary-action and consent-button hover). White on the printed plate; black glass (`negative-on-red`) on the negative plate, because white on the lighter negative red fails contrast.

### Secondary
- **Spectrum Blue** (`trace`): the measured trace on Fig. 1 and its component fills (`trace-soft`), body links, "good" result values, the selected table row, "yes" cells, the CV URL in print. In the negative plate it becomes `negative-trace`.

### Neutral
- **Coated White** (`paper`): page ground, the running head, action-box fill.
- **Pale Plate Grey** (`paper-2`): code and math-block ground only.
- **Figure Mat** (`figure-mat`): the off-white mat under raster figures and in the lightbox; it matches the PNG grounds and stays light in the negative plate.
- **Press Black** (`ink`): text, display type, plate rules, filled primary actions.
- **Secondary Ink** (`ink-2`): metadata, captions, folios, table headers, dimmed role text (8:1 on paper).
- **Hairline** (`hair`): row rules, mat borders, idle tool borders.
- **Negative plate** (`negative-*`): the same roles, inverted onto black glass.

### Named Rules
**The One Meaning Rule.** Blue means measured or linked; red means assigned, active or emphasised. Neither is decoration, and no third hue enters the interface.

**The On-Red Rule.** Text on a red fill always uses `on-red`, never a hard-coded white or `paper`; the negative plate flips it to black glass so the hover stays legible.

**The Light Mat Rule.** Raster figures sit on `figure-mat` with a hairline border in both themes; the negative plate never inverts or darkens a figure.

## Typography

**Display Font:** Libre Franklin (self-hosted variable, 100–900; fallbacks Franklin Gothic Medium, Arial Narrow, system-ui)
**Body Font:** Source Serif 4 (self-hosted variable with italic; fallbacks Georgia, Times New Roman)
**Label/Mono Font:** Libre Franklin for labels; system monospace for code and math

**Character:** A heavy grotesque for names, headings and every label, set tight like atlas plate titles, over a text serif that reads like the book's body copy.

### Hierarchy
- **Display** (800, clamp(2.6rem, 7.2vw, 5.75rem), 0.98, -0.035em): the name on the title plate; case-study titles use 800 at clamp(2.2rem, 5.6vw, 4.5rem), max 16ch; the 404 numeral at clamp(4rem, 14vw, 6rem).
- **Headline** (800, clamp(1.9rem, 3.6vw, 2.75rem), 1.05): plate headings.
- **Title** (750, clamp(1.45rem, 2.4vw, 1.9rem), 1.12): project entry titles; positions use 700 at 1.3rem; sub-section titles 750 at 1.25rem; index headings 750 at 1rem over a 1px ink rule.
- **Lead** (400 serif, 1.25rem, 1.5): pitch, plate leads and case-study ledes, max 34–40em.
- **Body** (400 serif, 1.125rem, 1.55; 1.0625rem under 860px): reading text, max 42em in case studies, list items max 68ch.
- **Label** (Libre Franklin 600, 0.875rem): captions, meta lines, folios, facts strips, table text; small row labels at 0.8125rem 700 in sentence case.

### Named Rules
**The Sans Labels Rule.** Anything that labels, counts or navigates is set in Libre Franklin; anything to be read is serif. Numbers in tables, dates and results use tabular lining figures.

**The Sentence Case Rule.** Labels, folios and table headers are sentence case at their size and weight; nothing in the system is set in tracked capitals.

**The Hanging Separator Rule.** A multi-part line such as the role line is built from phrase groups that never break internally above 560px; each "·" separator belongs to the group before it, so a wrap leaves the dot hanging at the line end and never starts a line with it.

## Layout

A single 1200px page (`page`) with 32px gutters (20px under 860px). Plates stack vertically with clamp(56px, 8vw, 104px) between them; each opens with a plate head: a 2px ink rule, the heading left and its folio right on a shared baseline. Inside plates the grid is asymmetric two-column at 56px column gap: title plate 7fr/5fr, profile 4fr/8fr, project entries 5fr/7fr (figure side alternates with `flip`), a figureless flagship entry carries `.entry.solo` and runs one full-width column with its body measure capped at 42em (its Problem/Solution/Impact block still prints), positions 3fr/9fr. Skills are a four-column index (two at ≤1020px, one at ≤560px); the Fig. 1 line list is three columns (two, then one).

Fig. 1 runs the full container width directly under the title plate. Under 860px the wide SVG is swapped for a compact version generated by the same script, every two-column grid collapses to one, entry figures cap at 560px, and the education table becomes stacked grid rows. The running head is sticky; on narrow screens its section links drop to a second row that scrolls sideways under a right-edge fade mask.

Print (A4, 9pt base) reorders the plates into CV order (about, skills, experience, projects, education), hides figures, actions, the running head, colophon and consent, and adds print-only contact and URL lines.

### Named Rules
**The Ruled Row Rule.** Lists of facts are ruled rows, never cards: positions, entries, index terms, degrees, results and the line list are separated by 1px hairlines, and a group opens on an ink rule.

## Elevation & Depth

Flat. Depth is conveyed by rules and by the sticky running head's 2px bottom rule, not by shadows. Two overlays are the only exceptions.

### Shadow Vocabulary
- **Lightbox lift** (`box-shadow: 0 24px 64px rgba(0, 0, 0, 0.32)`): the full-size figure dialog over a 62% ink backdrop.
- **Docked strip** (`box-shadow: 0 -6px 20px rgba(0, 0, 0, 0.06)`): the consent strip fixed to the bottom edge.

### Named Rules
**The Flat Plate Rule.** Nothing on the page itself casts a shadow. Only something that floats over the plate (a dialog, a docked strip) may.

## Shapes

Every corner is square (0px) — action boxes, tools, buttons, mats, the lightbox. Form is drawn with lines: 2px ink rules open the page head, plates, results tables and the colophon; 1px ink rules open lesser groups; 1px hairlines divide rows. Underlines are 1px at 40% of the text colour, solidifying on hover; feature hovers draw a 2px red rule (nav underline scaling from the left, entry title underline growing).

## Components

### Buttons (action boxes)
Ruled print boxes, confident and square.
- **Shape:** square (0px), 1px ink border, 42px tall, 16px side padding, Libre Franklin 600 at 0.9375rem, optional 16px line icon before the label.
- **Primary:** filled ink with paper text ("Email me"); hover turns the fill red with `on-red` text.
- **Default:** paper with ink border; hover inverts to ink fill.
- **Press:** 1px downward nudge (120ms); removed under reduced motion.
- **Copy email:** the label swaps in place to "Copied" with a 4px slide.
- **Consent buttons:** the same box at 38px / 14px padding, 0.875rem.
- On phones the action boxes stretch to share the row.

### Running head
- Sticky, paper ground, 2px ink bottom rule, 60px tall. Folio (name, bold, plus dimmed role) left; section links right in ink-2 500, with a 2px red underline scaling in from the left on the active link; tools after.
- **Tools:** 34px square-cornered boxes with a hairline border that darkens to ink on hover: "CV" (opens the CV PDF), "FR"/"EN", and the sun/moon theme toggle.

### Plate head
- 2px ink top rule, 12px padding; headline left, folio ("Plate II") right in label style at ink-2, baseline-aligned. The folio is part of the plate, never a label set above the heading.

### Fig. 1, the career spectrum (signature)
- An SVG plate: blue trace over dashed component fills, ink axis and year ticks, region brackets, red numbered assignment ticks. Its caption states the encoding. The numbered line list beneath is its legend: hovering or focusing an entry fills its component in red, dims other assignments to 35%, and vice versa. The trace draws itself once per session (1800ms) and assignments settle in a 70ms stagger.

### Figures
- Raster figures sit on the figure mat (10–12px padding, hairline border, darkening to ink on hover when linked). Case-study figures are auto-numbered "Fig. n" by a CSS counter, with the number set bold ink ahead of the ink-2 caption. Figures open full size in a lightbox with a mouse; on touch devices they link to the plain PNG with a "tap to enlarge" tag.

### Video thumbnails
- Plate IV lists explainer videos as a three-column grid (two under 860px, one under 560px): each thumbnail is a self-hosted JPEG on the figure mat linking to YouTube, followed by the title (sans 700, red underline growing on hover of title or thumbnail) and a meta line (series · episode · duration). The thumbnail link is hidden from assistive tech and the tab order; the title carries the link. No iframes, so nothing loads from YouTube before a click. The plate is hidden in print.

### Results and tables
- **Problem / Solution / Impact rows:** a two-column definition list on hairlines; the Impact label is red and its figures sans 750 tabular.
- **Key results (case studies):** a ruled table opened by a 2px ink rule, rows of label · value · note on hairlines; positive values in trace blue. Collapses to one column under 860px.
- **Data tables:** sans 0.875rem in a wrapper opened by a 2px ink rule and closed by 1px ink; they scroll inside the wrapper, never the page. Selected row tinted `trace-soft`.
- **Facts strip:** measured quantities in one ruled line, separated by hairline verticals.

### Consent strip
- Docked full-width to the bottom edge with a 1px ink top rule and the docked-strip shadow; text aligned to the page column; buttons as above, primary hover red with `on-red` text.
- On a first visit it appears only once the visitor has scrolled past 0.4 of the viewport height, never over the first screen; the footer "Cookies" link opens it at once.
- Under 560px it tightens: 10px padding, 0.8125rem text, 34px buttons.

## Do's and Don'ts

### Do:
- **Do** open every plate with a 2px ink rule and pair its heading with a right-aligned folio.
- **Do** set text on a red fill in `on-red`.
- **Do** use red only for assignments, emphasis, active state and focus (2px outline, 3px offset), and blue only for traces, links and good values.
- **Do** set every label, number and navigation item in Libre Franklin with tabular figures where values align.
- **Do** number figures "Fig. n" and caption them with what the encoding means.
- **Do** keep every new surface printable: decide what its print stylesheet hides or reorders.
- **Do** keep motion short and eased with `cubic-bezier(0.23, 1, 0.32, 1)`, and drop transforms under reduced motion.

### Don't:
- **Don't** round corners or add card boxes, chips or pills; use ruled rows and keyword lines separated by middots.
- **Don't** cover the first screen with the consent strip or any other overlay on load.
- **Don't** add shadows to anything that sits on the page.
- **Don't** introduce a third accent hue or decorative gradients.
- **Don't** set labels in tracked capitals or put small labels above headings.
- **Don't** darken or invert raster figures in the negative plate.
- **Don't** bring back terminal styling: dark-first pages, prompt glyphs, monospace display type.
