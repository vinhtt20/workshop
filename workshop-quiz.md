# DevOps vs DevSecOps — Câu Đố Tương Tác Cho Workshop

> **Mục đích:** Tạo không khí vui, ghi nhớ kiến thức qua game.
> **Format:** 3 vòng · mỗi vòng 5 câu · dùng giơ tay / bấm số / Kahoot

---

## VÒNG 1: KHỞI ĐỘNG — DevOps 101 (Dễ)

> Dùng sau SLIDE 6 (DORA). Cho khán giả làm quen.

### Q1: "CALMS có 5 chữ cái. Chữ C viết tắt cho từ gì?"

**A.** Communication  
**B.** Culture ✅  
**C.** Compliance  
**D.** CI/CD  

> **Giải thích nhanh (10s):** Culture là nền tảng. Nếu thiếu shared ownership và blameless culture, automation không cứu được team.  
> **🤫 Mẹo presenter:** Hỏi thêm — "Ai nghĩ là CI/CD?" — đó là lỗi phổ biến nhất.

---

### Q2: "Theo DORA 2024, Elite team deploy nhiều hơn Low team bao nhiêu lần?"

**A.** 127 lần ✅  
**B.** 973 lần  
**C.** 5 lần  
**D.** 1000 lần  

> **Giải thích nhanh:** 127× là số DORA 2024. 973× là từ DORA 2019 — đã cũ, đừng dùng nữa.  
> **🤫 Mẹo presenter:** "973× từng được nhắc nhiều — nhưng đó là số liệu 2019. Chúng ta dùng số mới nhất."

---

### Q3: "DORA viết tắt của?"

**A.** DevOps Research and Assessment ✅  
**B.** Development Operations Rapid Automation  
**C.** Digital Operations Risk Analysis  
**D.** Đáp án khác  

> **🤫 Mẹo presenter:** Câu này dễ nhưng hay quên. Nếu ai trả lời đúng — cho 1 tràng vỗ tay.

---

### Q4: "4 DORA metrics gồm những gì? (chọn đủ 4)"

**A.** Deployment frequency, Lead time, MTTR, Change failure rate ✅  
**B.** Uptime, Response time, Error rate, Throughput  
**C.** Velocity, Story points, Sprint commitment, Velocity  

> **🤫 Mẹo presenter:** Đây là câu hỏi team. Chia phòng làm 2 bên. Bên nào đủ 4 metrics trước là thắng.

---

### Q5: "Đúng hay Sai: DevOps = Jenkins + Docker + Kubernetes."

**A.** Sai ✅  
**B.** Đúng  
**C.** Chỉ đúng nếu có thêm Prometheus  

> **Giải thích nhanh:** DevOps là văn hóa (CALMS). Tools chỉ hỗ trợ.  
> **🤫 Mẹo presenter:** Câu này đảm bảo 90% phòng sẽ trả lời sai. Dừng 3 giây sau khi hỏi để tạo kịch tính.

---

## VÒNG 2: TĂNG TỐC — DevSecOps (Trung bình)

> Dùng sau SLIDE 15 (so sánh DevOps vs DevSecOps). Đã có kiến thức nền.

### Q6: "Khác biệt lớn nhất giữa DevOps và DevSecOps là gì?"

**A.** DevSecOps dùng nhiều tool hơn  
**B.** DevSecOps chạy chậm hơn  
**C.** AI chịu trách nhiệm security: Cả team ✅  
**D.** DevSecOps không cần DevOps  

> **Giải thích nhanh:** Trong DevOps, security là việc của security team. DevSecOps: cả team, dẫn dắt bởi dev.  
> **🤫 Mẹo presenter:** Đây là câu hỏi "triết lý" — dùng để kiểm tra xem khán giả có hiểu bản chất hay chỉ nhớ tool.

---

### Q7: "Shift Left nghĩa là gì?"

**A.** Chuyển code từ repo cũ sang repo mới  
**B.** Kiểm tra bảo mật sớm hơn trong vòng đời phát triển ✅  
**C.** Chuyển từ on-prem lên cloud  
**D.** Giảm số lượng security team  

> **🤫 Mẹo presenter:** Dùng tay để minh họa: tay trái đưa sang phải = shift left. Khán giả sẽ nhớ bằng thị giác.

---

### Q8: "SAST, SCA, DAST, IAST — cái nào quét source code tĩnh?"

**A.** SAST ✅  
**B.** SCA  
**C.** DAST  
**D.** IAST  

> **Giải thích nhanh:** **S**AST = **S**tatic — đọc code không chạy. D**AST** = **D**ynamic — chạy app rồi mới quét.  
> **🤫 Mẹo presenter:** "Mẹo nhớ: SAST có chữ S = Static = Source code đứng yên."

---

### Q9: "Policy-as-Code có thể ví như?"

**A.** Một bộ luật giao thông tự động ✅  
**B.** Một cuốn sách dày 500 trang  
**C.** Một con robot hút bụi  
**D.** Một chiếc khóa cửa  

> **Giải thích nhanh:** Policy = luật. Admission controller = camera. Policy engine = cảnh sát.  
> **🤫 Mẹo presenter:** Câu vui — cho khán giả tự do sáng tạo đáp án trước khi công bố.

---

### Q10: "Công cụ nào là 'thuần YAML' cho Policy-as-Code trên K8s?"

**A.** GateKeeper (OPA + Rego)  
**B.** Kyverno ✅  
**C.** Checkov  
**D.** Falco  

> **🤫 Mẹo presenter:** "Kyverno = Kubernetes + YAML. GateKeeper = OPA + Rego (học phí cao hơn)."

---

## VÒNG 3: ĐỈNH CAO — Case Studies & Số Liệu (Khó)

> Dùng sau SLIDE 28 (Epilogue). Kiểm tra toàn bộ kiến thức.

### Q11: "Nối sự kiện với năm:"

```
SolarWinds    → A. 2021
Log4Shell     → B. 2020
Codecov       → C. 2021
```

**Đáp án:** SolarWinds → 2020, Log4Shell → 12/2021, Codecov → 04/2021

> **🤫 Mẹo presenter:** Đây là câu hỏi team. Viết lên bảng hoặc slide riêng.

---

### Q12: "Số 18.000 trong vụ SolarWinds là gì?"

**A.** Số tổ chức bị tấn công thành công  
**B.** Số tổ chức nhận bản cập nhật chứa backdoor ✅  
**C.** Số dòng code bị thay đổi  
**D.** Số tiền thiệt hại (triệu USD)  

> **Giải thích nhanh:** 18.000 = số tải bản cập nhật. Dưới 100 bị tấn công thực sự. Thông tin này thường bị báo chí nói sai.  
> **🤫 Mẹo presenter:** Đây là "piège" — nhiều người sẽ nhầm. Dùng câu này để nhấn mạnh: "đây là lý do chúng ta cần kiểm chứng số liệu".

---

### Q13: "CVSS của Log4Shell là bao nhiêu?"

**A.** 7.5  
**B.** 9.9  
**C.** 10.0 ✅  
**D.** 8.5  

> **🤫 Mẹo presenter:** "10.0 — điểm tuyệt đối. Chỉ những lỗ hổng nghiêm trọng nhất mới đạt điểm này. Log4Shell là một trong số đó."

---

### Q14: "80% — con số này nói về gì?"

**A.** % pipeline có security gate  
**B.** % codebase hiện đại là dependency ✅  
**C.** % khách hàng bỏ đi sau breach  
**D.** % công ty đã áp dụng DevSecOps  

> **Nguồn:** Snyk 2024  
> **🤫 Mẹo presenter:** "80% code bạn đang chạy — không phải do team bạn viết. Nó là dependency. Và bạn không quét nó. Câu hỏi: team bạn có SCA không?"

---

### Q15: "Câu nào SAI về DevSecOps?"

**A.** DevSecOps thay thế hoàn toàn DevOps ✅ (SAI)  
**B.** DevSecOps = shift left + security as code + shared responsibility  
**C.** 3 tháng đầu có thể chậm hơn 10-20%  
**D.** Mỗi giai đoạn DevOps cần ít nhất 1 biện pháp bảo mật  

> **Giải thích nhanh:** DevSecOps KHÔNG thay thế DevOps — nó kế thừa và mở rộng.  
> **🤫 Mẹo presenter:** Đây là câu tổng kết. Ai trả lời đúng là hiểu bài.

---

## BONUS: Mini Game "Truth or Lie"

> Có thể chơi xuyên suốt workshop. Presenter đọc 1 câu — khán giả giơ tay nếu nghĩ là **Thật** hoặc **Giả**.

1. **"DevOps là về tools."** → GIẢ (nó là về văn hóa)
2. **"Team Elite deploy nhiều hơn 127 lần team Low."** → THẬT (DORA 2024)
3. **"Số 18.000 SolarWinds là số bị tấn công."** → GIẢ (là số nhận update, không phải bị hack)
4. **"Security as Code nghĩa là viết policy bằng code."** → THẬT
5. **"DevSecOps làm chậm team mãi mãi."** → GIẢ (3 tháng đầu chậm, sau 6 tháng nhanh hơn)

---

## BONUS 2: "Who Am I?" — Đố tool

> Đọc mô tả, khán giả đoán tên tool.

**"Tôi quét source code của bạn mà không cần chạy app. Tôi tìm SQLi, XSS, secret hardcode."** → **Semgrep / SAST tool**

**"Tôi là danh sách nguyên liệu cho software. Log4Shell sẽ không làm bạn mất 5 ngày nếu có tôi."** → **SBOM (CycloneDX / Syft)**

**"Tôi viết policy bằng Rego. Tôi linh hoạt, mạnh mẽ — nhưng học tôi thì hơi mệt."** → **GateKeeper / OPA**

**"Tôi chặn bất thường runtime trên K8s. Tôi thấy khi có process lạ chạy trong container."** → **Falco**

---

## Cách tổ chức

| Vòng | Khi nào chơi | Thời gian | Cách chơi |
|------|-------------|-----------|-----------|
| **Vòng 1** | Sau SLIDE 6 (DORA) | 3 phút | Giơ tay chọn A/B/C/D |
| **Vòng 2** | Sau SLIDE 15 (So sánh) | 4 phút | Bấm số 1-4 trên tay |
| **Vòng 3** | Sau SLIDE 28 (Epilogue) | 5 phút | Team chia nhóm · Viết đáp án |
| **Mini game** | Xen kẽ giữa các chương | 30s/lần | "Truth or Lie" |

### Nếu không có thời gian:
- **Chỉ chơi Vòng 1 + Vòng 3 — 5 câu.** (8 phút)
- **Hoặc chọn 3 câu hay nhất:** Q6 (khác biệt DevOps vs DevSecOps), Q12 (SolarWinds số thật), Q15 (câu tổng kết).

### Phần thưởng gợi ý:
- Trả lời đúng nhiều nhất → Sticker "Security Champion" / 1 cup coffee
- Hoặc đơn giản: vỗ tay + công nhận "Elite Performer"

---

*Thiết kế cho workshop DevOps vs DevSecOps V2 · Thời gian chơi: 12-15 phút · Phù hợp 10-50 người*
