# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository

Single-file workshop slide deck: `devops-vs-devsecops.html`. A self-contained Vietnamese-language (`lang="vi"`) presentation on DevOps vs DevSecOps with 21 slides (the numbered comments in source only go up to "SLIDE 12 · THANKS" — extra slides exist without numbered headers; trust `grep -c 'class="slide'`, not the comments). No build system, no dependencies installed locally — fonts load from Google Fonts CDN at runtime.

Companion docs in this repo:
- `SHARING.md` — clean, fact-checked Vietnamese write-up of the same content, intended for sharing alongside (or in place of) the deck. Numbers in here are verified; numbers in the HTML are not all verified — see `MANAGER-REVIEW.md`.
- `MANAGER-REVIEW.md` — prioritized fix list for the slide deck (Blockers / Quality / Upgrades / Engagement).
- `team-review/` — raw per-role audit reports (analytics, devops expert, audit, manager).

## Running

Open the HTML file directly in a browser (`open devops-vs-devsecops.html`) or serve the directory with any static server (e.g. `python3 -m http.server`).

## Architecture

Everything lives in one file with three blocks: `<style>` (≈lines 10–520), `<div class="deck">` containing 12 `<section class="slide">` elements (≈lines 525–989), and a `<script>` block (≈lines 995–1052).

- **Slide visibility** is driven by a single `.active` class — `show(i)` toggles it and the `slideIn` CSS keyframe handles the transition. Exactly one slide is active at a time.
- **Navigation**: keyboard (arrows/space/PageUp-Down/Home/End/digits 0–9/F for fullscreen), on-screen `.nav` buttons, and a global click handler that advances unless the click hits `.nav`, `a`, or `button`. Adding interactive elements inside a slide requires accounting for this click-to-advance behavior.
- **Count-up animations** run on any element with `data-target="<number>"` whenever its slide becomes active (`animateCounters()`).
- **Stagger animations** apply to direct children of `.stagger` containers via `:nth-child` delays in CSS — there are pre-defined delays up to `:nth-child(6)`; more children need additional CSS rules.
- **Slide count** is read dynamically from the DOM (`document.getElementById('tot')`), so adding/removing `<section class="slide">` elements updates the counter automatically.
- **Design tokens** are CSS custom properties in `:root` (colors, shadows, borders) — prefer reusing these over hardcoding values to keep slides visually consistent. The background is a layered effect: `.bg-aurora` (blurred gradient blobs), `.bg-grid` (masked grid), `.bg-noise` (SVG turbulence).
