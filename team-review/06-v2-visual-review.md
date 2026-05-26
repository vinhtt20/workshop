# V2 Visual / UX Review — devops-vs-devsecops-v2.html

**VERDICT: DEMO-READY (with one minor cosmetic polish recommended).**

The deck is structurally sound, renders deterministically, navigates cleanly, and inherits v1's design language faithfully. Only one user-visible nit: every slide's per-slide topbar counter says `/ 25` while the deck actually has 27 sections (the bottom nav widget shows the correct count dynamically). Not a blocker — the bottom counter is the authoritative one.

## Structure check

| Check | Result |
|---|---|
| `class="slide"` count | 27 |
| `</section>` count | 27 (matches) |
| Initial `.active` slides | 1 (slide 1, `title-slide active`) |
| `<span id="tot">` | Set dynamically via `slides.length` (line 1335) — auto-correct |
| HTML balance | No unclosed tags found; spot checks of dense slides (17/18/22/25) clean |

## CSS / design-language parity with v1

All `:root` tokens identical to v1: `--bg-0/1/2`, `--fg`, `--muted`, `--cyan`, `--violet`, `--pink`, `--rose`, `--amber`, `--ink`, `--border`, `--shadow-lg`. `.bg-aurora`, `.bg-grid`, `.bg-noise` all present (lines 41–55). `.slide.active` animation defined (line 62, `slideIn .7s cubic-bezier`).

**Stagger:** v2 extends `nth-child` to `(7)` (v1 stopped at 6). I audited every `.stagger` container's direct-child count — the heaviest are 6 cards (slides 4, 17, 22) and 5 (slides 3, 5-bottom-grid, 19, 21, 24). **All within the 7-rule range. No silent non-animating children.**

## Script check

- Keyboard: `ArrowRight / Space / PageDown / Enter` → next; `ArrowLeft / PageUp / Backspace` → prev; `Home` / `End` / `F` / `0–9` all wired (lines 1352–1362).
- Click-to-advance excludes `.nav`, `a`, `button` (line 1365). Good.
- `animateCounters()` runs on every `show()` plus on initial load (lines 1343, 1391).
- **Count-up backward compatibility:** for elements with only `data-target` (e.g. `127`, `5`, `100`), `prefix=''`, `suffix=''`, `divisor=1` → falls through to `Math.round(val).toLocaleString()`. Verified intact. The extended `data-prefix="$"` `data-suffix="M"` `data-divisor="100"` on slide 9's `488` correctly renders `$4.88M`.
- Fonts: Google Fonts link includes `JetBrains Mono` weights 400/500/700 (line 9). All `<pre class="codeblock">` blocks reference it (line 160). 

## Worst-case 1280×720 overflow risk

Estimated by direct-child density + computed content height.

| Slide | Risk | Note |
|---|---|---|
| 17 (SAST/DAST/SCA…) | LOW–MED | 6 cards in g-3 grid (2 rows of 3) + lesson + h2. Tight but fits at 720p. |
| 18 (7-stage YAML) | LOW | `<pre>` has `overflow-y:auto` and `flex:1`; right column is 3 cards. Self-managed scroll inside codeblock. |
| 22 (KPI dashboard) | MED | 6 kpi-cards + lead + lesson. Densest slide. May need a `font-size:13px` knock-down on `.kpi-note` if presenter uses a 1280×720 projector. |
| 25 (Roadmap 12 tháng) | LOW–MED | 4 columns × ~4 bullets each + lesson. Fits if browser zoom = 100%. |

No slide has >40 direct text children. No duplicate or empty slides. Chapter dividers (slides 7, 12, 16) are intentionally minimal.

## Slide-by-slide summary

- **Slides 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 19, 20, 21, 23, 24, 26, 27: OK** — clear focal point (mega-title / hero stat / hero h2 / mega-quote), within stagger budget, presenter cues present where appropriate (`.lesson`, `.qr-hint` on closer).

Issues table (slides with anything worth flagging):

| Slide | Issue | Severity |
|---|---|---|
| 2–25 (all numbered) | Hardcoded topbar shows `NN / 25` but deck has 27 slides. Bottom nav counter is dynamic and correct. | Minor cosmetic |
| 17 | 6 cards + lesson + h2 is tight at 720p but fits; no fix needed | Watch |
| 18 | Codeblock relies on internal scroll if YAML grows; current 35-line YAML fits | Watch |
| 22 | Densest slide; consider trimming `.kpi-note` if presenting on a small projector | Watch |

## Presenter cues / interactive demo notes

`.lesson` blocks (BÀI HỌC 01–16) act as presenter takeaways on most content slides. Slide 23 has explicit reflection questions Q1–Q3. Closing slide (27) shows keyboard shortcuts. No further cues needed for a 30–35 min talk.

## Recommended (non-blocking) polish

1. Replace hardcoded `NN / 25` topbar labels with `NN / 27`, or strip the `/ 25` suffix entirely and rely on the bottom counter.
2. If the projector is confirmed 1280×720, knock `.kpi-note` font down to 12.5px on slide 22.

Neither is a blocker. Ship it.
