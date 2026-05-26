# Manager Review — Tổng hợp team audit

> Manager: tổng kết review từ 4 chuyên gia (Analytics, DevOps Senior, Audit, Manager). Ra danh sách hành động ưu tiên cho `devops-vs-devsecops.html` (21 slides).

## Quyết định review

**Verdict: APPROVE WITH FIXES.** Deck có cấu trúc kể chuyện tốt, call-to-action cụ thể, định nghĩa cốt lõi đúng. **Không nên present trước khi sửa nhóm A** — có 3 lỗi sự kiện cứng. Nhóm B và C có thể sửa song song trong sprint.

## Nhóm A — Phải sửa trước buổi share (BLOCKER)

| # | Slide | Lỗi | Fix |
|---|---|---|---|
| A1 | 6 | CALMS ghi sai tác giả là "Jez Humble và John Willis" | Sửa thành **Damon Edwards và John Willis** |
| A2 | 7 | Số DORA "973×, 6570×" trộn các năm 2019 và 2021, gọi là "DORA 2023" | Đổi sang DORA **2024**: deploy ~**127×**, change-failure thấp hơn **~5×**. Ghi rõ năm |
| A3 | 9 | "$90B Microsoft" cho Log4Shell không có nguồn | Bỏ con số, viết "chi phí toàn cầu hàng tỉ USD" |
| A4 | 9 | "18.000+ tổ chức bị compromise" (SolarWinds) là **MISLEADING** — đó là số tải bản update, không phải bị tấn công | Sửa: "18.000 tổ chức **nhận bản cập nhật chứa backdoor**; dưới 100 bị tấn công thật sự" |
| A5 | 9 | "29.000+ companies bị lộ credentials" (Codecov) cũng misleading | Sửa: "ảnh hưởng tiềm tàng tới 29.000 khách hàng" |

## Nhóm B — Nên sửa (chất lượng)

| # | Slide | Vấn đề | Fix |
|---|---|---|---|
| B1 | 10 | IBM cost curve 1×→100× là số liệu "huyền thoại" (Bossavit phản bác) | Đổi sang **NIST 2002: ~30×**. Hoặc dùng làm ẩn dụ và ghi rõ "ước lượng" |
| B2 | Thêm slide mới sau slide 6 | Thiếu business case bằng tiền | Stat card 4 số: **$4.88M** (IBM 2024), **30–100×** shift-left, **66%** churn sau breach (PwC), **$80–150k/năm** DevSecOps team 30 dev |
| B3 | 9 (so sánh) | Thiếu dòng "ai sở hữu security" | Thêm dòng: DevOps = security team; DevSecOps = **cả team, dẫn đầu bởi dev** |
| B4 | 11 (90-day plan) | Quá ngắn | Mở rộng thành **roadmap 12 tháng / 4 pha** (xem SHARING.md §8) |
| B5 | 12 (DevSecOps definition) | Thiếu **Security as Code** | Bổ sung trụ cột này; nhắc supply-chain risk + NIST SSDF (SP 800-218) |
| B6 | 14 (speed vs security) | Diễn đạt tuyệt đối "không đánh đổi" | Thêm nuance: ngắn hạn chậm hơn (do thêm scan), lợi ích đến sau 3–6 tháng |
| B7 | 16 (15 dòng YAML) | Junior/manager hiểu sai "copy là xong" | Thêm 1 câu: "YAML là 10%, 90% còn lại là triage, fix, training, process" |
| B8 | 20 ("không an toàn = không tồn tại") | Quá FUD | Đổi: "Bảo mật yếu làm tăng rủi ro kinh doanh đáng kể" |

## Nhóm C — Nâng cấp (impact cao, công sức vừa)

| # | Mục | Việc |
|---|---|---|
| C1 | **Thêm slide compliance** | 3 quy định: **Nghị định 13/2023/NĐ-CP** (VN), **PCI-DSS v4.0**, **ISO/IEC 27001:2022**. Audience VN bắt buộc biết |
| C2 | **Thêm slide KPI cho leadership** | 6 KPI: MTTR vuln, % pipeline có gate, MTTD, escape rate, deploy frequency, lead time. Nhấn: theo dõi **đồng thời** tốc độ + an toàn |
| C3 | **Thêm slide "5 cách giết DevSecOps"** | Anti-pattern cho manager: mua tool thay vì đổi process; không training budget; siloed; thiếu sponsor; bỏ qua DX |
| C4 | **Mở rộng SAST/DAST** | Thêm **IAST** (Contrast Security) và bổ sung **SBOM** (CycloneDX/SPDX). Story: SBOM giúp tra Log4Shell trong 5 phút |
| C5 | **Thêm khái niệm còn thiếu** | GitOps (ArgoCD), Observability 3 trụ cột (OpenTelemetry), Progressive delivery (Argo Rollouts), Secret management (Vault), SLO + Error Budget |
| C6 | **Pipeline mẫu cập nhật** | Dùng YAML 7-stage trong SHARING.md §7 — đầy đủ secret-scan → SAST → SCA → IaC → image+SBOM+Cosign → canary → Falco |

## Nhóm D — Engagement (không phải nội dung)

| # | Khoảnh khắc | Đề xuất |
|---|---|---|
| D1 | Slide 3 (Agenda) | Giơ tay: "Ai đã có SAST trong CI?" — lấy baseline phòng |
| D2 | Slide 6–7 (stats) | Hỏi: "Team bạn deploy mấy lần/tuần?" |
| D3 | Slide 9 (case studies) | Storytelling 30s/case, **không đọc slide**. Hỏi: "Tối Log4Shell bạn làm gì?" |
| D4 | Slide 13 (augmented pipeline) | Demo live: `semgrep --config=auto` trên repo trong 60s |
| D5 | Slide 16 (toolbox) | QR clone repo demo, audience tự chạy pipeline tại chỗ |
| D6 | Slide 17 (maturity) | Yêu cầu giơ tay theo Level → show kết quả phòng |
| D7 | Slide 19 (anti-patterns) | Đổi thành quiz: "Đây là anti-pattern nào?" — audience đoán trước |

## Thứ tự thực thi đề xuất

1. **Hôm nay:** sửa **Nhóm A** (5 fix, ~30 phút). Đây là điều kiện cần để present.
2. **Trong sprint này:** Nhóm B (8 fix, ~1 ngày).
3. **Sprint sau:** Nhóm C (6 việc, ~2–3 ngày) — thêm 3 slide mới (compliance + KPI + anti-pattern), cập nhật pipeline mẫu, mở rộng roadmap.
4. **Trước buổi present:** practice với Nhóm D (engagement moments).

## Tham chiếu

- Báo cáo chi tiết: `team-review/01-analytics.md`, `team-review/02-devops-expert.md`, `team-review/03-audit.md`, `team-review/04-manager.md`
- Bản chia sẻ tổng hợp đã viết lại (clear + đầy đủ data đúng): `SHARING.md`
- Slide deck nguồn: `devops-vs-devsecops.html`
