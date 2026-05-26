# V2 Content Audit — devops-vs-devsecops-v2.html

**VERDICT: READY TO DEMO** (with 2 minor cosmetic notes — not blockers).

All 5 Nhóm A blockers, all 8 Nhóm B quality fixes, and all 6 Nhóm C upgrades are correctly applied. No factual regressions detected. Independent spot-checks pass.

## Nhóm A — BLOCKERS

| # | Status | Evidence |
|---|---|---|
| A1 — CALMS authors | PASS | Slide 4 (line 436): "Khung do **Damon Edwards** và **John Willis** đề xuất năm 2010". Citation line 468 reinforces. Zero occurrences of "Jez Humble" anywhere in deck. |
| A2 — DORA 2024 | PASS | Slide 6 (lines 519–548): eyebrow "DORA State of DevOps **2024**"; stat card target `127×`; lesson reads "~127× nhiều hơn… thấp hơn ~5×"; citation "Google Cloud · DORA State of DevOps Report 2024". The bogus 973×/6570× values are gone. |
| A3 — $90B Microsoft | PASS | Slide 10 (line 659): "Chi phí dọn dẹp toàn cầu **hàng tỉ USD** (chưa có con số chính thức duy nhất; các ước lượng đều ở quy mô tỉ đô)." Zero occurrences of "$90B" or "90B" in the file. |
| A4 — SolarWinds 18.000 | PASS | Slide 10 (line 653): "~18.000 tổ chức **nhận bản cập nhật chứa backdoor**; **dưới 100 bị tấn công thật sự** (theo điều tra Microsoft & FireEye)." Misleading phrasing eliminated. |
| A5 — Codecov 29.000 | PASS | Slide 10 (line 665): "**ảnh hưởng tiềm tàng tới ~29.000 khách hàng** dùng Codecov (số khách hàng bị lộ thật sự nhỏ hơn nhiều — phụ thuộc CI có chạy script không)." |

## Nhóm B — Quality

| # | Status | Evidence |
|---|---|---|
| B1 — IBM 1×→100× → NIST 30× | PASS | Slide 11 (lines 682–696): big stat "~30×" attributed to "NIST 2002 (Planning Report)"; explicit caveat citing Bossavit 2013; framed as "ẩn dụ định hướng". |
| B2 — Business-case stat card | PASS | New slide 9 (lines 603–639) with all four numbers: $4.88M (IBM 2024), 30–100× (NIST), 66% (PwC), $80–150k/năm. |
| B3 — "Ai sở hữu security" row | PASS | Slide 15 comparison table (line 814): "Security team riêng · gate-keeper" vs "Cả team, dẫn đầu bởi dev; Sec team là enabler/coach". |
| B4 — 12-month roadmap | PASS | Slide 25 (lines 1226–1280) replaces 90-day plan with 4 phases P1–P4 (0–3m, 3–6m, 6–12m, 12m+), each with KPI. Title slide 5 also previews "lộ trình 12 tháng". |
| B5 — Security as Code + SSDF | PASS | Slide 13 (lines 728–732) adds "Security as Code" pillar (4th); SSDF (SP 800-218) cited in lead text and in "Shared Responsibility" card. Now 4 pillars, not 3. |
| B6 — Speed vs security nuance | PASS | Slide 15 row (line 817): "Ngắn hạn chậm hơn · **sau 3–6 tháng cả hai cùng tăng**". |
| B7 — YAML is 10% caveat | PASS | Slide 18 (lines 951–952): warning box "YAML chỉ là 10%… 90% còn lại: triage findings, fix code, training, đổi process, security champion, exception workflow." |
| B8 — Soften FUD | PASS | Slide 26 epilogue (line 1297): "**Bảo mật yếu làm tăng rủi ro kinh doanh đáng kể**". The "không an toàn = không tồn tại" phrasing is gone (zero matches). |

## Nhóm C — Upgrades

| # | Status | Evidence |
|---|---|---|
| C1 — Compliance slide | PASS | New slide 21 (lines 1042–1078): three cards Nghị định 13/2023/NĐ-CP (with 01/07/2023 effective date, DPIA, 72h breach notice), PCI-DSS v4.0 (31/03/2025), ISO/IEC 27001:2022 (Annex A.14). |
| C2 — KPI slide | PASS | New slide 22 (lines 1080–1132): exactly 6 KPIs — MTTR vuln, % pipeline gate, MTTD, Escape rate, Deploy frequency, Lead time. Lesson stresses "cả 6 KPI… cùng tăng". |
| C3 — 5 ways to kill DevSecOps | PASS | New slide 24 (lines 1178–1223): five anti-patterns matching spec — tool over process, no training budget, siloed sec team, no exec sponsor, ignoring DX. |
| C4 — IAST + SBOM | PASS | Slide 17 (lines 843–893): title adds IAST and SBOM; IAST card cites Contrast; SBOM card cites CycloneDX/SPDX with Log4Shell-in-5-min story. |
| C5 — Missing concepts | PASS | New slide 20 (lines 961–1004): GitOps (ArgoCD/Flux), Observability 3 pillars + OpenTelemetry, Progressive Delivery (Argo Rollouts/Flagger), Secret Management (Vault), SLO + Error Budget. |
| C6 — 7-stage pipeline | PASS | Slide 18 (lines 897–956): YAML with 7 gates — secret-scan, SAST, SCA+IaC, threat-model, image-sign-sbom (Cosign), deploy-canary (SLO), runtime-defense (Falco). |

## Independent spot-checks

- CALMS authors: PASS. "Damon Edwards và John Willis" appears 2× (lines 436, 468). "Jez Humble": 0 hits.
- "$90B" / "90B": 0 hits. PASS.
- "18.000+ tổ chức bị compromise" misleading phrasing: 0 hits. Replaced with accurate "nhận bản cập nhật chứa backdoor". PASS.
- Nghị định 13/2023: present on slide 21 and referenced on slide 26 closing card. PASS.
- DORA 2024 stats: "~127×" and "~5×" both present, year 2024 stated explicitly 5× on slide 6. PASS.
- $4.88M IBM 2024: consistent on slides 9 (business case), 11 (lesson), and 26 (epilogue). PASS.
- 66% PwC churn: on slide 9 and slide 26. PASS.
- $80–150k/năm: on slide 9 and slide 25 P4 budget. PASS.

## Minor notes (not blockers)

1. Title slide says "5 chương · **25 slides**" (line 365) but file actually has 27 `<section class="slide">` blocks (title + 25 numbered + big-idea epilogue + thanks). Numbering "XX / 25" on topbars treats epilogue + thanks as outside the count. Internally consistent — but the prompt referenced "27 slides claimed", so worth aligning the title meta to "27" or treating epilogue/thanks as 26/27 if preferred.
2. Slide 9 stat card visually shows "$150" with caption "$80–150k/năm" — animated counter targets 150 only. Acceptable but the headline number alone could read as $150 without the caption. Cosmetic.

No factual regressions found. Deck is presentation-ready.
