# Analytics Report — Workshop "DevOps vs DevSecOps"

## 1. Audience fit — Khán giả phù hợp

**Đối tượng chính:** Lập trình viên, DevOps engineer, tech lead người Việt, 2–7 năm kinh nghiệm. Đã quen Git, CI/CD, Docker. Có nghe "bảo mật" nhưng chưa làm bài bản.

**Họ đã biết:** Pipeline CI cơ bản (GitHub Actions, GitLab CI); khái niệm "shift left" mơ hồ qua blog; vài tên tool (Snyk, SonarQube) — chưa dùng sâu.

**Họ chưa biết:** Khác biệt thật sự giữa SAST · DAST · SCA · IaC scan; threat modeling là gì, làm khi nào; cách thuyết phục sếp đầu tư bảo mật bằng **con số**.

**Điều hook họ:** Case thực (SolarWinds, Log4Shell); "15 dòng YAML là đủ"; lộ trình 30·60·90 ngày — concrete, không trừu tượng.

## 2. Thống kê hiện đại nên bổ sung

Deck hiện chỉ có 1 số liệu nặng cân (IBM 1×→100×, hơi cũ). Nên thêm:

1. **4.88 triệu USD** — chi phí trung bình 1 vụ data breach toàn cầu năm 2024, cao nhất lịch sử. *(IBM Cost of a Data Breach Report 2024)*
2. **68%** vụ breach có yếu tố "non-malicious human element" (cấu hình sai, lộ secret, click phishing). *(Verizon DBIR 2024)*
3. **Mean Time to Remediate (MTTR)** lỗ hổng critical trung bình **55 ngày**; nhiều team còn >200 ngày. *(Verizon DBIR 2024 + Edgescan Vulnerability Stats Report 2024)*
4. **74%** developer nói họ chịu trách nhiệm bảo mật code mình viết — nhưng chỉ **52%** team có chính sách bảo mật rõ ràng. *(GitLab Global DevSecOps Report 2024)*
5. **Elite DORA performers** deploy nhiều hơn **127 lần** và change-failure rate thấp hơn **~5 lần** so với low performers. *(Google Cloud DORA State of DevOps 2024)*
6. **77%** dự án có ít nhất 1 lỗ hổng trong dependency trực tiếp; trung bình **~40 vuln transitive/project**. *(Snyk State of Open Source Security 2024)*
7. **Shift-left ROI:** fix bug ở design rẻ hơn production **~100×**. *(NIST + IBM SSI, dẫn lại 2023)*

→ Chèn 2–3 số này vào **Slide 5 (DevOps stats)** và **Slide 10 (cost curve)**.

## 3. Learning outcomes

Sau buổi này, người tham dự có thể:

1. **Giải thích** bằng 1 câu vì sao DevSecOps không phải "DevOps + scan tool", mà là **tái phân phối trách nhiệm**.
2. **Phân biệt** 4 loại scan (SAST · DAST · SCA · IaC) và biết khi nào dùng cái nào.
3. **Đọc hiểu** một `.gitlab-ci.yml` có security stage, và thêm Semgrep/Trivy vào pipeline của mình.
4. **Tự đánh giá** team đang ở Level 1–5, và biết bước kế tiếp.
5. **Trình bày** ROI shift-left bằng con số cho sếp non-tech.
6. **Tránh** ít nhất 3/6 anti-pattern phổ biến.

## 4. Engagement gaps

| Slide | Rủi ro | Đề xuất |
|---|---|---|
| **3 (Agenda)** | Liệt kê khô. | Giơ tay: "Ai đã có SAST trong CI?" — lấy baseline phòng. |
| **6–7 (DevOps stats)** | Nhiều người đã biết. | Thêm 1 stat DORA 2024 + hỏi: "Team bạn deploy mấy lần/tuần?" |
| **9 (3 case studies)** | Đoạn dài text. | Kể như **storytelling 30s/case** — không đọc slide. Hỏi: "Tối Log4Shell bạn làm gì?" |
| **10 (cost curve)** | Số liệu IBM SSI cũ. | Thay/bổ sung bằng IBM Cost of Data Breach 2024 (4.88M USD). |
| **13 (augmented pipeline)** | 16 ô dày đặc. | Demo live: chạy `semgrep --config=auto` trên 1 repo trong 60s. |
| **16 (toolbox + code)** | Kỹ thuật cao điểm. | QR clone repo demo, audience tự chạy pipeline tại chỗ. |
| **17 (maturity)** | Self-assessment trôi qua. | Yêu cầu giơ tay theo Level — show kết quả phòng. |
| **19 (anti-patterns)** | Cuối buổi, năng lượng tụt. | Đổi thành quiz: "Đây là anti-pattern nào?" cho audience đoán trước. |

## Tóm tắt 1 dòng

Deck có **cấu trúc kể chuyện tốt** và **call-to-action cụ thể**. Điểm yếu: **dữ liệu hơi cũ** và **thiếu khoảnh khắc tương tác** ở 2/3 cuối. Cập nhật 3–4 con số 2024 + thêm 3 moment hỏi/giơ tay/demo là đủ để nâng tầm.
