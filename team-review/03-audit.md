# Báo cáo Audit – Workshop "DevOps vs DevSecOps"

Người review: Audit Reviewer. Ngày: 2026-05-14. Quan điểm: hoài nghi, kiểm chứng.

---

## 1. Kiểm chứng các con số và case study

| Claim trong slide | Tình trạng | Đề xuất sửa |
|---|---|---|
| Slide 2: "CI/CD nhanh hơn 200 lần" | NEEDS SOURCE | Bỏ con số "200 lần" hoặc gắn nguồn DORA. Đây là ẩn dụ, không phải số liệu. |
| Slide 7: DORA – Elite deploy "973x" nhiều hơn Low | LIKELY OUTDATED | DORA 2023 đã đổi cách phân loại (không còn 4 tier rõ ràng). Cần chuyển sang DORA 2024 hoặc nói rõ "theo State of DevOps 2021". |
| Slide 7: Lead time và MTTR "6570x" | MISLEADING | Con số 6570 lần là từ Accelerate 2019, không phải DORA 2023. Trích sai năm. Sửa nguồn hoặc bỏ. |
| Slide 7: Change failure rate "3x thấp hơn" | NEEDS SOURCE | Số liệu DORA gần nhất là khoảng 2x–3x. Ghi rõ "khoảng 2–3 lần". |
| Slide 9: SolarWinds "18.000+ tổ chức bị compromise" | MISLEADING | 18.000 là số tổ chức tải bản update có backdoor. Số bị tấn công thực sự dưới 100 (theo CISA/Microsoft). Phải phân biệt rõ. |
| Slide 9: Log4Shell – Microsoft ước tính dọn dẹp "$90B" | NEEDS SOURCE | Không có nguồn chính thức Microsoft cho con số này. Có thể nhầm với ước tính của Cybereason hoặc bài blog. Nên bỏ hoặc đổi sang "chi phí toàn cầu hàng tỉ USD". |
| Slide 9: Codecov "29.000+ companies bị lộ credentials" | MISLEADING | 29.000 là số khách hàng Codecov, không phải số bị lộ thật. Sửa thành "ảnh hưởng tiềm tàng tới 29.000 khách hàng". |
| Slide 10: IBM "1x → 100x" cost curve | LIKELY OUTDATED | Nghiên cứu IBM Systems Sciences Institute từ những năm 1970–80, không có link công khai gốc. Laurent Bossavit đã chỉ ra đây là số liệu "huyền thoại". Nên đổi sang số NIST 2002: fix ở production đắt hơn ~30 lần fix ở thiết kế. |
| Slide 19: "80% codebase hiện đại là dependencies" | VERIFIED (approx) | Sonatype 2023 ghi ~90%. OK, có thể giữ. |

---

## 2. Độ chính xác của định nghĩa

- **DevOps (slide 6):** CALMS được đề xuất bởi **Damon Edwards và John Willis**. Slide ghi "Jez Humble và John Willis" – sai. Quote phía dưới ghi đúng. Phải sửa.
- **DevSecOps (slide 12):** Định nghĩa "trách nhiệm chung, mọi giai đoạn" đúng tinh thần NIST SP 800-204D và Gartner. Nhưng thiếu cụm "**security as code**" – một trụ cột quan trọng. Khuyến nghị thêm trụ cột thứ 4 hoặc gộp vào "Automate Everything".
- Định nghĩa **không nhắc** tới quản lý rủi ro chuỗi cung ứng (NIST SP 800-218, SSDF) – đây là phần lõi DevSecOps hiện đại sau SolarWinds.

---

## 3. Mảng tuân thủ và quy định bị thiếu

Deck hầu như không nói về compliance. 3 quy định **bắt buộc** đề cập cho khán giả Việt Nam:

1. **Nghị định 13/2023/NĐ-CP** về bảo vệ dữ liệu cá nhân (hiệu lực 01/07/2023). Áp dụng cho mọi công ty xử lý dữ liệu người dùng VN. Yêu cầu DPIA, thông báo vi phạm trong 72 giờ.
2. **PCI-DSS v4.0** – nếu hệ thống chạm vào dữ liệu thẻ. Có yêu cầu rõ về SAST/SCA và quản lý lỗ hổng.
3. **ISO/IEC 27001:2022** – tiêu chuẩn quốc tế nhiều khách hàng B2B yêu cầu, có Annex A.14 về phát triển an toàn.

(GDPR và SOC 2 nên nhắc thêm nếu khán giả làm với khách EU/Mỹ.)

---

## 4. Nguy cơ hiểu sai

| Vị trí | Hiểu sai có thể xảy ra | Cách diễn đạt đúng |
|---|---|---|
| Slide 14: "Speed vs Security – cả hai cùng tăng, không đánh đổi" | Junior nghĩ DevSecOps **luôn** nhanh hơn DevOps. | Thực tế: ngắn hạn pipeline chậm hơn vì thêm scan. Lợi ích đến sau 3–6 tháng khi giảm rework. |
| Slide 16: "15 dòng YAML là đủ DevSecOps cơ bản" | Manager nghĩ chỉ cần copy YAML là xong. | YAML chỉ là 10% công việc. 90% còn lại: triage, fix, đào tạo, quy trình. |
| Slide 19: "SCA quan trọng **hơn** SAST" | Team có thể bỏ SAST. | Đúng hơn: SCA có ROI cao hơn lúc bắt đầu, nhưng cả hai đều cần. |
| Slide 20: "Không an toàn = không tồn tại" | Quá tuyệt đối, dễ bị xem là FUD. | Nên đổi: "Bảo mật yếu làm tăng rủi ro kinh doanh đáng kể". |
| Slide 10: Cost curve 100x | Sếp ép team fix mọi finding ngay lập tức. | Nên kèm: ưu tiên theo risk, không phải mọi CVE đều cần fix gấp. |

---

## 5. Checklist tự audit (8 câu Yes/No)

1. Pipeline có **chặn merge/deploy** khi phát hiện CVE HIGH/CRITICAL không? (không phải chỉ cảnh báo)
2. Mọi repo đều có **SCA** quét dependency tự động trên mỗi PR không?
3. Team có làm **threat model** cho feature mới trước khi viết code không?
4. Developer có thể tự fix finding bảo mật mà **không cần** chờ security team duyệt không?
5. Có **SBOM** (CycloneDX hoặc SPDX) cho mỗi release production không?
6. Có **secret scanning** ở pre-commit và CI để tránh leak credential không?
7. Có **runtime monitoring** (Falco, Wazuh hoặc tương đương) phát hiện hành vi bất thường ở production không?
8. Có quy trình **patch CVE mới** trong dưới 72 giờ cho lỗ hổng critical không?

Nếu trả lời "Có" dưới 4 câu: team mới chỉ là DevOps + một tool bảo mật gắn thêm, chưa phải DevSecOps thực sự.

---

**Kết luận:** Deck có cấu trúc tốt, thông điệp rõ. Nhưng nhiều **con số định lượng cần kiểm tra lại nguồn**, định nghĩa CALMS sai tác giả, và **thiếu hoàn toàn phần compliance** – đặc biệt Nghị định 13/2023 rất quan trọng cho audience Việt Nam. Cần sửa trước khi present.
