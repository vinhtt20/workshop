# DevOps vs DevSecOps — Speaker Script (Workshop V2)

> **Format:** 5 chương · 30 slides · 30–35 phút  
> **Trình độ:** Intermediate · DevOps / Dev · Security Engineer / Manager  
> **Ngôn ngữ:** Tiếng Việt (thuật ngữ chuyên ngành giữ nguyên tiếng Anh)  
> **Tác giả:** Expert Practitioner's Guide

---

## Mục lục nhanh

| Chương | Thời gian | Slides |
|--------|-----------|--------|
| Cinematic Intro | 2:30 | 1 (5 scenes) |
| CH.I — Tốc độ (DevOps) | 4:30 | 04–06 |
| CH.II — Khoảng trống | 6:00 | 07–11 |
| CH.III — Hợp đồng mới | 5:00 | 12–15 |
| CH.IV — Thực chiến | 9:00 | 16–25 |
| CH.V — Hành trình | 4:00 | 26–29 |
| Q&A | 3:00 | 30 |

---

> **MẸO TRÌNH BÀY TỔNG THỂ:**
> - **Giọng điệu:** Tự tin, dứt khoát. Bạn đang dạy, không phải đọc slide.
> - **Tương tác:** Đặt câu hỏi mở đầu mỗi chương. Giơ tay khảo sát.
> - **Kể chuyện:** 3 case study (SolarWinds, Log4Shell, Codecov) kể như chuyện — không đọc số liệu khô.
> - **Demo:** Nếu có thể, chạy `semgrep --config=auto` và `trivy fs .` live trên 1 repo demo.
> - **Vũ đạo:** Khi nói đến "Shift left", tay trái sang phải. "Pipeline" — tay vẽ vòng tròn.

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## CINEMATIC INTRO — Hack Stories (2:30 phút)
<!-- ═══════════════════════════════════════════════════════════════════════ -->

> **Mục đích:** Gây ấn tượng mạnh ngay từ đầu. Không phải "chào mừng đến workshop" — mà đưa khán giả vào không khí ngay.

### Scene 1: Calm before the storm [~20s]

**Lời nói:**
> "Hãy tưởng tượng: Internet — một mạng lưới không ngừng kết nối. Hàng tỉ thiết bị. Hàng triệu dòng code. Mỗi ngày, có 30.000 website bị tấn công — và hầu hết chúng ta không thấy điều đó."

**Khi nào chuyển:** Ngay sau "không thấy điều đó" → scene 2 xuất hiện.

**EXPERT INSIGHT:**
Con số 30.000 website/ngày là từ báo cáo của SiteLock (2023). Điểm đáng chú ý: không phải 30.000 website *lớn* — đa số là website nhỏ, không có security team. Điều này đặt câu hỏi: "Nếu không có security team thì ai bảo vệ?" Câu trả lời: pipeline của bạn.

---

### Scene 2: SolarWinds [~35s]

**Lời nói:**
> "Tháng 12, 2020. SolarWinds. Kẻ xâm nhập nằm ngay trong pipeline build. Họ chèn backdoor vào — chính quy trình CI/CD. Khi khách hàng update phần mềm 'chính chủ' — họ vô tình tự cài mã độc."
> "Khoảng 18.000 tổ chức nhận bản cập nhật đó — trong đó có Bộ Tài chính Mỹ, Microsoft, FireEye."

**EXPERT INSIGHT — Cần nói thêm (nếu thời gian cho phép):**
- Đây không phải lỗi của developer SolarWinds. Họ code sạch, test đầy đủ.
- Vấn đề: **build pipeline không được bảo vệ**. Attacker chiếm được credentials của build server.
- Bài học: **Trust your pipeline, verify everything.** Không tin bất kỳ output nào từ pipeline nếu không được sign.
- SolarWinds đã dạy ngành công nghiệp 1 bài học đắt: **mã nguồn sạch ≠ build output an toàn.**

**Số liệu đã kiểm chứng:**
- 18.000 tổ chức: số lượng tải bản update chứa backdoor.
- Dưới 100 tổ chức thực sự bị tấn công (nguồn: Microsoft & FireEye investigation).
- Tránh nói "18.000 bị compromise" — đó là thông tin sai, gây FUD.

---

### Scene 3: Log4Shell [~35s]

**Lời nói:**
> "Một năm sau, tháng 12 năm 2021. Log4Shell. CVE-2021-44228. CVSS 10.0 trên 10.0."
> "Chỉ một dòng log — attacker chiếm được toàn bộ server. Một thư viện logging, tưởng vô hại — hóa ra là tử huyệt."
> "Chi phí dọn dẹp toàn cầu: lên tới hàng tỉ USD."

**EXPERT INSIGHT — Nội dung chuyên sâu:**
- Log4j là *transitive dependency* — hầu hết team không biết mình đang dùng nó.
- Đây là lý do **SBOM (Software Bill of Materials)** ra đời: nếu có SBOM, chỉ mất 5 phút để biết mình có bị ảnh hưởng không.
- CVE này lộ ra 1 vấn đề lớn: **dependency scanning không được ưu tiên** trong DevOps truyền thống.
- CVSS 10.0 là điểm hiếm — chỉ những lỗ hổng dễ khai thác nhất, ảnh hưởng lớn nhất mới đạt.

**Khi nào chuyển:** Sau "hàng tỉ USD" — dừng 1 nhịp (pregnant pause). Rồi nói tiếp.

---

### Scene 4: Codecov [~30s]

**Lời nói:**
> "Tháng 4, 2021. Codecov. Một dòng trong script bash — một dòng duy nhất — bị sửa âm thầm."
> "2 tháng không ai phát hiện. Mỗi lần CI chạy, secrets, tokens, env vars — tất cả bị gửi ra ngoài."
> "29.000 khách hàng bị ảnh hưởng — tiềm tàng."

**EXPERT INSIGHT:**
- Codecov Bash Uploader là thứ hàng nghìn team dùng hàng ngày mà không ai đọc code.
- Đây là **supply chain attack thế hệ thứ 2** — không tấn công source code, tấn công CI tooling.
- Bài học: **không bao giờ trust external CI scripts mù quáng.** Hash check. Sign. Verify.
- Số 29.000 là "ảnh hưởng tiềm tàng" — số thực tế bị lộ nhỏ hơn, phụ thuộc vào CI config của từng khách hàng.

---

### Scene 5: Solution — DevSecOps [~20s]

**Lời nói:**
> "Giải pháp không phải thêm một đội bảo mật. Cũng không phải mua thêm tool."
> "Giải pháp là **DevSecOps** — bảo vệ từng dòng code, ở mọi giai đoạn."
> "Shift Left. Security as Code. Policy-as-Code."
> "Bảo mật không phải một bước — nó là thuộc tính của toàn bộ pipeline."

**Chuyển tiếp:** "Và đó chính xác là những gì chúng ta sẽ học trong 30 phút tới."

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 1 · COVER [~45s]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

**Lời nói:**
> "Chào mừng mọi người đến với workshop: DevOps vs DevSecOps — A Practitioner's Guide."
> "Tôi là [tên bạn]. Hom nay chúng ta sẽ nói về tốc độ, an toàn, và lý do hai thứ đó — hóa ra — bổ trợ chứ không đánh đổi."
> "Workshop có 5 chương, 29 slides, khoảng 30–35 phút. Trình độ intermediate — phù hợp cho cả Developer, DevOps và Manager."

**Khi nào chuyển:** Ngay sau khi giới thiệu xong.

**TƯƠNG TÁC:** "Trước khi bắt đầu, cho tôi xin show of hands — ai đã có CI/CD pipeline rồi? Ai có security scan trong pipeline?" — ghi nhận baseline của phòng.

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 2 · OPENING HOOK — Log4Shell [2:00]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

> **Mục đích:** Kể câu chuyện Log4Shell như một *narrative*, không phải slide số liệu.

**Lời nói (kể chậm, có nhịp):**
> "9:47 PM, tối thứ Sáu, tháng 12 năm 2021."
> "Một developer commit dòng cuối cùng, ấn push, rồi đóng laptop về nhà ăn tối."
> "Pipeline xanh. Tests xanh. Deploy thành công. Mọi thứ hoàn hảo — theo định nghĩa của DevOps."
> (dừng 1 nhịp)
> "Hai tuần sau — CVE-2021-44228. Log4Shell."
> "Đoạn code hoàn hảo đó vừa mở một cánh cửa cho cả hành tinh đi vào."

**EXPERT INSIGHT:**
Câu chuyện này không phải kể để gây sợ hãi. Nó đặt câu hỏi: **"Pipeline xanh có đủ không?"**
DevOps giúp chúng ta deploy nhanh — nhưng CI/CD cũng giúp lỗ hổng đến tay người dùng *nhanh hơn*.
Workshop hôm nay không dạy bạn bỏ DevOps. Nó dạy bạn thêm một lớp vào.

**TƯƠNG TÁC:** "Tối hôm đó — 9:47 PM ngày Log4Shell — bạn đang làm gì?" — vài giây để khán giả nhớ lại.

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 3 · AGENDA [1:00]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

**Lời nói:**
> "Sau 30 phút, bạn sẽ rời đi với 3 thứ:"
> "Một — bức tranh tinh thần rõ ràng về DevOps và DevSecOps, và tại sao chúng kế thừa chứ không đối lập."
> "Hai — một khung tham chiếu: 5 cấp độ trưởng thành và 6 KPI để tự đánh giá team bạn."
> "Ba — một lộ trình 12 tháng, 4 pha, cụ thể để bắt đầu ngay thứ Hai tuần sau — không cần xin ngân sách lớn."

**Chuyển tiếp:** "Bắt đầu với Chương Một: Tốc độ."

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 4 · CALMS Framework — DevOps Definition [2:00]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

> ⚠️ **A1 FIX:** Tác giả là **Damon Edwards và John Willis** (2010), KHÔNG phải Jez Humble.

**Lời nói:**
> "Nhiều người nghĩ DevOps là Jenkins, Docker, Kubernetes. Sai."
> "DevOps là một framework văn hóa — và khung tham chiếu chính thống nhất là CALMS, do Damon Edwards và John Willis đề xuất năm 2010."
> "5 trụ cột: Culture, Automation, Lean, Measurement, Sharing."
> "Tools không tạo ra DevOps. Chúng hỗ trợ DevOps đã có sẵn trong văn hóa."

**EXPERT INSIGHT — Giải thích từng trụ cột:**

| Trụ cột | Ý chính | Nếu thiếu |
|---------|---------|-----------|
| **Culture** | Shared ownership. Blameless postmortem. "You build it, you run it." | Dev đẩy code xong đổ lỗi cho Ops |
| **Automation** | Build, test, deploy, infra — tự động. Con người làm việc máy làm tốt hơn. | Sợ deploy, mỗi lần release là 1 lần căng thẳng |
| **Lean** | Loại bỏ lãng phí. Small batches, fast feedback. | Chờ đợi, handover, rework — tất cả là waste |
| **Measurement** | DORA metrics. Không đo = không biết. | "Tôi nghĩ team tôi ổn" — không có số |
| **Sharing** | Cross-team knowledge. Internal open-source. | Siloed knowledge, bus factor = 1 |

**KHI NÀO CHUYỂN:** Sau "rộng hơn nữa" — ra hiệu chuyển slide.

**QUOTE ĐỂ GHI ĐIỂM:**
> *"DevOps is the practice of operations and development engineers participating together in the entire service lifecycle."* — Damon Edwards

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 5 · DevOps Lifecycle — 8 Stages [1:30]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

**Lời nói:**
> "DevOps lifecycle không phải đường thẳng — nó là vòng lặp vô tận: Plan → Code → Build → Test → Release → Deploy → Operate → Monitor, rồi feedback quay lại Plan."
> "Nửa đầu Dev-centric: focus vào velocity và code quality."
> "Nửa sau Ops-centric: focus vào uptime, reliability."
> "Trước DevOps, mỗi nửa thuộc về một team khác — và giữa họ là một bức tường. DevOps phá bức tường đó."
> "Nhưng trong 8 giai đoạn này — không có giai đoạn nào tên Security."

**EXPERT INSIGHT:**
Đây là điểm mù quan trọng nhất. Vòng lặp DevOps giải quyết Dev vs Ops, nhưng không giải quyết Security vs phần còn lại. Bảo mật — trong mô hình gốc — chỉ xuất hiện ở cuối pipeline dưới dạng pen-test trước release.

**CÂU CHUYỂN:** "Và đó là lúc chúng ta nói về DORA metrics — để thấy DevOps thực sự mang lại giá trị thế nào."

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 6 · DORA 2024 Metrics [1:30]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

> ⚠️ **A2 FIX:** Dùng DORA **2024** — deploy ~127×, change failure ~5× thấp hơn. KHÔNG dùng số "973×, 6570×" từ các năm 2019/2021.

**Lời nói:**
> "Google Cloud DORA khảo sát hàng nghìn team mỗi năm. Đây là 4 chỉ số quan trọng nhất."
> "Elite performers deploy nhiều hơn Low performers ~127 lần."
> "Tỷ lệ change failure thấp hơn ~5 lần."
> "Lead time dưới 1 ngày. MTTR dưới 1 giờ."
> "Điểm quan trọng: dữ liệu này được lặp lại nhiều năm liền. Đây không phải ước lượng — đây là bằng chứng."

**EXPERT INSIGHT:**
DORA 2024 còn cho thấy 1 điều thú vị: **team có security tích hợp sâu** không hề chậm hơn — thực tế, họ có throughput cao hơn. Điều này phá vỡ myth "security làm chậm dev".

**BÀI HỌC 03 CHO KHÁN GIẢ:**
> Tốc độ và chất lượng không đánh đổi nhau. Team DevOps tốt deploy **nhiều hơn** và **ít lỗi hơn** cùng lúc.

**TƯƠNG TÁC:** "Team bạn deploy mấy lần một tuần? Hãy giơ tay — 1 lần/tuần? Hàng ngày? Nhiều hơn?"

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 7 · CH.II DIVIDER — Khoảng trống [0:30]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

**Lời nói:**
> "DevOps cho chúng ta tốc độ. Rất nhiều tốc độ."
> "Nhưng tốc độ không miễn phí."
> "Chương Hai — Khoảng trống. Cái giá mà nhiều công ty đã trả."

> Giọng chậm lại, nghiêm túc hơn.

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 8 · Security Gap [1:30]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

**Lời nói:**
> "Trong DevOps gốc, bảo mật nằm ở cuối line: pen-test trước release, audit mỗi quý."
> "Vấn đề: khi deploy tăng từ 1 lần/tháng lên 50 lần/ngày — security team thành cổ chai."
> "3 vấn đề chính: Một — pen-test 2 tuần, trong 2 tuần đó team đã deploy 100 lần."
> "Hai — security team bị xem là kẻ thù của tốc độ. Developer tìm cách bypass."
> "Ba — 80% codebase hiện đại là dependency. DevOps gốc không quét dependency. Pipeline build, CI script, base image — tất cả đều là blind spot."

**EXPERT INSIGHT:**
Ba vấn đề này không phải lỗi của DevOps. DevOps sinh ra để giải Dev vs Ops — và nó làm điều đó cực tốt. Nhưng nó không giải được Sec vs phần còn lại.
Đây không phải thất bại của DevOps — đây là **khoảng trống tự nhiên** mà DevSecOps ra đời để lấp.

**KHI NÀO CHUYỂN:** Sau "blind spot" — chuyển slide.

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 9 · Business Case [1:30]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

> **NEW SLIDE B2** — Business case bằng số cho leadership.

**Lời nói:**
> "Đây là 4 con số bạn cần khi xin ngân sách DevSecOps. Tất cả đều có nguồn."
> "Một: $4.88 triệu — chi phí trung bình một vụ data breach (IBM 2024). Tăng 10% so với năm trước."
> "Hai: 30–100× — fix bug ở production đắt hơn fix ở IDE. Bug security ở production ~$7,600; bắt ở IDE ~$80."
> "Ba: 66% khách hàng không quay lại sau breach."
> "Bốn: $80–150k/năm — chi phí DevSecOps cho team 30 người. Chưa bằng 3% của 1 vụ breach."

**EXPERT INSIGHT:**
> Nếu manager hỏi "tốn bao nhiêu?" — câu trả lời đúng là: "Tốn chưa bằng 3% chi phí một vụ breach."
> Đây không phải chi phí compliance. Đây là **đòn bẩy cạnh tranh**.
> Câu hỏi đúng không phải "bao nhiêu tiền?" — mà là **"bao nhiêu rủi ro?"**

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 10 · Case Studies — 3 Đêm thay đổi ngành [2:30]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

> ⚠️ **A3, A4, A5 FIXES:**
> - Bỏ "$90B Microsoft" cho Log4Shell (không nguồn). Nói "hàng tỉ USD".
> - SolarWinds: "18.000 tổ chức nhận bản cập nhật chứa backdoor — dưới 100 bị tấn công thực sự"
> - Codecov: "ảnh hưởng tiềm tàng tới 29.000 khách hàng"

**Lời nói (kể chuyện, đừng đọc):**

**SolarWinds:**
> "Tháng 12, 2020. SolarWinds Orion. Attacker không hack source code — họ hack pipeline build. Khi khách hàng update phần mềm 'chính chủ', backdoor tự động được cài. Thông minh."
> "Quy mô: 18.000 tổ chức tải bản cập nhật. Dưới 100 bị tấn công thật. Nhưng trong số đó có: Bộ Tài chính Mỹ, Microsoft, FireEye."

**Log4Shell:**
> "12/2021. CVE-2021-44228. CVSS 10.0 — điểm hiếm. Một thư viện logging. Một dòng log. RCE toàn bộ server."
> "Không ai biết mình dùng Log4j vì nó là transitive dependency. Hàng trăm triệu hệ thống. Chi phí toàn cầu hàng tỉ USD."

**Codecov:**
> "04/2021. Một dòng script bash. 2 tháng không ai phát hiện. 29.000 khách hàng ảnh hưởng tiềm tàng."

**BÀI HỌC CHUNG:**
> Cả 3 vụ đều chung một mẫu: dependency, build pipeline, CI script — những thứ DevOps truyền thống không bao giờ check. Bạn không thể bảo vệ thứ bạn không nhìn vào.

**TƯƠNG TÁC:** "Tối Log4Shell — team bạn làm gì?" (khoảng 10s nghe responses)

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
## SLIDE 11 · Cost Curve [1:00]
<!-- ═══════════════════════════════════════════════════════════════════════ -->

> ⚠️ **B1 FIX:** Nói "ước lượng" — không nói như sự thật tuyệt đối. Bossavit (2013) đã phản bác.

**Lời nói:**
> "Đây là đường cong chi phí — ước lượng cổ điển từ NIST 2002."
> "Design → Code → Testing → Release → Production. Chi phí tăng theo cấp số mũ: 1× → ~6× → ~15× → ~30× → ~100×."
> "Con số chính xác đã được tranh luận — nhưng xu hướng thì rõ ràng: phát hiện càng muộn, sửa càng đắt."
> "Bài toán bảo mật không phải vấn đề kỹ thuật. Nó là vấn đề **kinh tế học**. Fix sớm = tiết kiệm. Shift-left có ROI thuyết phục được CFO."

***
<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- CHƯƠNG III — HỢP ĐỒNG MỚI -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

## SLIDE 12 · CH.III DIVIDER — Hợp đồng mới [0:30]

**Lời nói:**
> "Chương Ba — Hợp đồng mới."
> "DevSecOps không phải DevOps + thêm một team. Nó tái định nghĩa ai chịu trách nhiệm cái gì — và khi nào."
> "Chúng ta đang ký lại hợp đồng giữa Dev, Ops, và Security."

---

## SLIDE 13 · DevSecOps Definition — 4 Trụ Cột [2:00]

> ⚠️ **B5 FIX:** Đã bổ sung **Security as Code** là trụ cột thứ 2 + supply-chain + NIST SSDF.

**Lời nói:**
> "DevSecOps = bảo mật là trách nhiệm chung, ở mọi giai đoạn. Không phải thêm bước scan vào CI — mà là tái phân phối trách nhiệm."
> "4 trụ cột:"

**1. Shift Left** — "Dịch chuyển bảo mật về bên trái. Kiểm tra ngay khi gõ code: IDE plugin, pre-commit hook, PR scan. Không đợi tới production."

**2. Security as Code** — "Chính sách bảo mật viết bằng code — được test, version, tự động thực thi. OPA, Conftest, Kyverno, Sentinel. PDF 50 trang thành code 50 dòng."

**3. Automate Everything** — "SAST, SCA, DAST, IaC, secret scan — tất cả chạy tự động trong pipeline. Nếu phải nhớ thì sẽ quên."

**4. Shared Responsibility** — "Dev sửa code. Security team coach, không gatekeep. Cả team chịu trách nhiệm, dẫn dắt bởi developer."

**EXPERT INSIGHT — NIST SSDF (SP 800-218):**
Đây là chuẩn vàng của Mỹ cho secure software development. NIST SP 800-218 (Secure Software Development Framework) định nghĩa 4 nhóm thực hành:
1. **Prepare** — chuẩn bị (training, tool, policy)
2. **Protect** — bảo vệ source code, pipeline, dependency
3. **Produce** — sinh build an toàn, signed, SBOM
4. **Respond** — phản ứng khi có CVE mới

**BÀI HỌC 08:**
> Nếu chỉ nhớ một câu: **"Bảo mật không phải là một bước — mà là thuộc tính của toàn bộ pipeline."**

---

## SLIDE 14 · Augmented Pipeline [1:30]

**Lời nói:**
> "Mỗi giai đoạn DevOps có một 'điểm chèn' bảo mật riêng. Đây là pipeline thực tế của các công ty trưởng thành nhất."
> "Plan → Threat Modeling. Code → SAST. Build → SCA + SBOM. Test → DAST/IAST. Release → Sign. Deploy → IaC + Policy. Operate → Runtime. Monitor → SIEM."
> "Hai loại phòng vệ: Proactive (đi tìm lỗ hổng trước — Threat Model, SAST, IaC scan) và Reactive (bắt khi có chuyện — SIEM, Runtime, Falco)."

**EXPERT INSIGHT:**
Proactive quan trọng hơn — một attacker chỉ cần đúng 1 lần. Defense phải đúng mọi lần. Nhưng hầu hết công ty chỉ làm reactive. Vì proactive khó hơn, cần tư duy, cần training. Reactive thì chỉ cần mua tool.

**CHỈ SỐ NÊN NHỚ:**
Team chỉ làm reactive phát hiện lỗ hổng **trung bình 197 ngày** sau khi bị khai thác (IBM 2024). Team làm proactive + reactive phát hiện trong **vài giờ**.

---

## SLIDE 15 · Comparison Table — DevOps vs DevSecOps [1:30]

**Lời nói:**
> "9 tiêu chí. 9 khác biệt cốt lõi. Slide này đáng screenshot."
> (đi nhanh qua các hàng, dừng ở 3 điểm quan trọng nhất):

**Dừng ở điểm 1 — "Ai chịu trách nhiệm security?":**
> "Đây là khác biệt lớn nhất. Trong DevOps: security team riêng, làm gatekeeper. Trong DevSecOps: cả team, security là enabler/coach."

**Dừng ở điểm 2 — "Speed vs Security":**
> "Thẳng thắn: 3 tháng đầu DevSecOps làm chậm 10–20%. Có thêm scan, thêm check, thêm process."
> "Nhưng sau 3–6 tháng: hòa vốn. Sau 12 tháng: nhanh hơn — vì ít rollback, ít hotfix, ít audit bất ngờ."

**Dừng ở điểm 3 — "Supply chain":**
> "80% codebase là dependency. Nếu DevOps không quét dependency — bạn đang bỏ qua 80% rủi ro."

**BÀI HỌC 09:**
> DevSecOps không thay thế DevOps — nó kế thừa và mở rộng. Mọi tool DevOps bạn đang dùng vẫn dùng được.

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- CHƯƠNG IV — THỰC CHIẾN -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

## SLIDE 16 · CH.IV DIVIDER — Thực chiến [0:20]

**Lời nói:**
> "Đủ lý thuyết. Chương Bốn — Thực chiến. Công cụ, pipeline thật, compliance, KPI, và roadmap 12 tháng."

---

## SLIDE 17 · 5 Loại Quét + SBOM [1:30]

> **C4 UPDATE:** Đã thêm IAST + SBOM.

**Lời nói:**
> "5 loại quét bảo mật bạn cần biết:"

| Loại | Quét gì | Khi nào | Tool |
|------|---------|---------|------|
| **SAST** | Source code — SQLi, XSS, secret hardcode | Mỗi PR | Semgrep, SonarQube, CodeQL |
| **SCA** | Thư viện — CVE đã biết | PR + nightly | Snyk, Trivy, Dependabot |
| **DAST** | App đang chạy — như hacker từ ngoài | Staging | OWASP ZAP, Burp |
| **IAST** | App đang chạy, có agent bên trong | Staging/QA | Contrast Security |
| **IaC Scan** | Terraform, K8s YAML — misconfig | Mỗi PR | Checkov, tfsec, Kyverno |

**Về SBOM:**
> "SBOM — Software Bill of Materials. Giống như danh sách nguyên liệu trên bao bì thực phẩm."
> "Lần sau có Log4Shell, bạn search SBOM mất **5 phút** — không phải 5 ngày."
> "Tool: Syft (sinh SBOM), CycloneDX (format chuẩn)."

**EXPERT INSIGHT — Thứ tự ưu tiên:**
> Nếu phải chọn 2: **SCA + SBOM** là quan trọng nhất. Vì 80% codebase là dependency. SAST thì tốt để có — nhưng SCA và SBOM là must-have.

---

## SLIDE 18 · Pipeline Mẫu 7 Gate [2:00]

> **C6 UPDATE:** Pipeline 7-stage như SHARING.md.

**Lời nói:**
> "Pipeline mẫu 7 gate — đây là target state cho team muốn trưởng thành DevSecOps:"

1. **Gate 1 — Secret scan** (Gitleaks): Chặn leak secret ngay từ commit
2. **Gate 2 — SAST** (Semgrep): Quét source code tĩnh
3. **Gate 3 — SCA** (Trivy): Quét dependency CVE
4. **Gate 4 — IaC + Policy** (Checkov + Conftest): Quét Terraform, K8s
5. **Gate 5 — Image + SBOM + Sign** (Trivy + Syft + Cosign): Scan image, sinh SBOM, ký Cosign
6. **Gate 6 — Canary deploy** (ArgoCD + Flagger): Canary 10%, auto-rollback nếu SLO vỡ
7. **Gate 7 — Runtime defense** (Falco): Bắt bất thường runtime

**NGUYÊN TẮC VÀNG:**
> Mỗi gate `exit 1` khi gặp HIGH/CRITICAL. **Fail fast, fix early.**
> Scan phải < 5 phút — nếu PR chờ 30 phút, dev sẽ tự tắt scan.

**EXPERT INSIGHT:**
> Quan trọng nhất trong slide này: **"YAML chỉ là 10%. 90% còn lại là triage, fix, training, process."**
> Mọi người thấy pipeline YAML đẹp và nghĩ "xong rồi". Không. Cài scan mất 1 ngày. Duy trì, triage findings, train dev sửa lỗi — mất 1 năm.

---

## SLIDE 19 · 5 Companion Concepts [1:00]

**Lời nói:**
> "5 khái niệm đi kèm bạn sẽ gặp trong thế giới DevSecOps:"
> **GitOps** (ArgoCD) — Git là single source of truth cho infra
> **Observability** (OpenTelemetry) — 3 trụ cột: logs, metrics, traces
> **Progressive Delivery** (Flagger, Argo Rollouts) — canary, blue-green
> **Secret Management** (Vault) — không hardcode secret trong code/config
> **SLO + Error Budget** — "Cho phép lỗi bao nhiêu %?" quyết định tốc độ deploy

**BÀI HỌC:** "Biết tên + biết dùng tool nào = đủ để bắt đầu."

---

## SLIDE 20 · Policy-as-Code [1:30]

**Lời nói:**
> "Nếu các bạn chưa biết về Policy-as-Code, hãy nghĩ đơn giản:"
> "Policy = luật giao thông. Admission Controller = camera phạt nguội. Policy Engine = cảnh sát (GateKeeper, Kyverno)."
> "Policy-as-Code biến PDF chính sách 50 trang thành code — được test, version, tự động thực thi."
> "Không còn 'tôi không biết policy đó' — policy đã chặn từ đầu."

**EXPERT INSIGHT:**
> OPA (Open Policy Agent) là chuẩn công nghiệp. Viết policy bằng Rego — ngôn ngữ có học phí nhất định, nhưng một khi đã viết, policy có thể dùng cho mọi hệ thống (K8s, Terraform, Istio, Envoy).

---

## SLIDE 21 · GateKeeper vs Kyverno [1:30]

**Lời nói:**
> "Hai công cụ Policy-as-Code phổ biến nhất cho Kubernetes:"
> **GateKeeper:** OPA + Rego. Linh hoạt, dùng được ngoài K8s. Học phí cao (Rego).
> **Kyverno:** YAML thuần. 200+ policy mẫu. Bắt đầu nhanh. Chỉ cho K8s.

**QUYẾT ĐỊNH:**
> "Không biết bắt đầu từ đâu? Bắt đầu với Kyverno. Sau 6 tháng, thêm GateKeeper cho use case đặc thù."
> "Team backend — GateKeeper (họ quen với logic/rule). Team K8s thuần — Kyverno."

---

## SLIDE 22 · Speed vs Security — Nói thật [1:30]

> ⚠️ **B6 FIX:** Không nói "không đánh đổi" tuyệt đối — ngắn hạn CHẬM hơn 10–20%.

**Lời nói:**
> "Tôi sẽ nói thật: 3 tháng đầu — chậm hơn 10–20%. Có scan mới, process mới, đội ngũ chưa quen."
> "Tháng 3–6: hòa vốn. Team bắt đầu quen."
> "Tháng 6–12: nhanh hơn — vì ít rollback hơn, ít hotfix hơn, ít audit bất ngờ hơn."
> "DORA 2024 xác nhận: team có security tích hợp tốt có throughput cao hơn team không có."

**EXPERT INSIGHT:**
> 3 tháng đầu đó là đầu tư — giống như học chạy xe máy: ban đầu chậm hơn đi bộ. Nhưng sau khi biết — bạn đi nhanh hơn rất nhiều.
> "Ngắn hạn chậm 15%. Dài hạn nhanh 30%. Đây là cam kết trung thực."

---

## SLIDE 23 · Compliance [1:30]

> **C1 UPDATE (NEW):** 3 quy định cho audience VN.

**Lời nói:**
> "Đặc biệt cho các bạn ở Việt Nam — 3 quy định phải biết:"

**1. Nghị định 13/2023/NĐ-CP:**
> "Bảo vệ dữ liệu cá nhân. Hiệu lực từ 01/07/2023. Áp dụng cho MỌI công ty xử lý dữ liệu người dùng Việt Nam."
> "Yêu cầu: DPIA (đánh giá tác động), thông báo vi phạm trong **72 giờ**."
> Điểm đáng chú ý: khung phạt chưa rõ nhưng trend là tăng dần.

**2. PCI-DSS v4.0:**
> "Nếu chạm dữ liệu thẻ tín dụng. Yêu cầu: SAST/SCA định kỳ, quản lý lỗ hổng."
> "Phiên bản 4.0 có hiệu lực 2024 — khắt khe hơn v3.2.1."

**3. ISO/IEC 27001:2022:**
> "Chuẩn quốc tế khách hàng B2B hay yêu cầu. Annex A.14: secure development."

**BÀI HỌC:**
> DevSecOps tự sinh evidence cho cả 3. Compliance = byproduct, không phải mục tiêu riêng.

---

## SLIDE 24 · KPI Dashboard [1:30]

> **C2 UPDATE (NEW):** 6 KPI cho leadership.

**Lời nói:**
> "Lãnh đạo cần số — đây là 6 KPI để theo dõi:"

**Security KPIs**
- **MTTR vuln critical** < 7 ngày (< 24h cho zero-day)
- **% pipeline có security gate** > 90%
- **MTTD (Mean Time to Detect)** < 1 giờ (phải có log + alert)
- **Escape rate** < 5% (vuln lọt prod / tổng vuln)

**Speed KPIs (DORA)**
- **Deployment frequency** hàng ngày+
- **Lead time for changes** < 1 ngày

**NGUYÊN TẮC:**
> Theo dõi đồng thời tốc độ (DORA) và an toàn (Security KPI). Nếu security kéo chậm tốc độ — bạn đang làm sai.

---

## SLIDE 25 · Maturity Model [1:00]

**Lời nói:**
> "5 cấp độ DevSecOps maturity. Đây là để tự đánh giá, không phải để khoe."
> "L1 — Ad-hoc: làm theo cảm hứng. L2 — Reactive: sửa khi có chuyện."
> "L3 — Integrated: SAST + SCA trong pipeline, có block. L4 — Continuous: thêm DAST, IaC, SBOM."
> "L5 — Self-Healing: tự động fix."
> "Hơn 80% công ty đang L1 hoặc L2 — OK, quan trọng là biết hướng đi."

**3 CÂU HỎI TỰ ĐÁNH GIÁ:**
1. Pipeline có block deploy khi phát hiện CVE HIGH/CRITICAL không?
2. Bao lâu rồi team chưa làm threat modeling?
3. Bạn có biết container hiện tại dùng version nào của log4j không?

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- CHƯƠNG V — HÀNH TRÌNH -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

## SLIDE 26 · 5 Anti-patterns [1:30]

> **C3 UPDATE (NEW):** Anti-patterns cho manager.

**Lời nói:**
> "5 cách phổ biến nhất để giết chết DevSecOps:"

**1. Mua tool thay vì đổi process**
> "Tool = 20%. Process + con người = 80%. Mua tool rồi không thay đổi cách làm việc = không đi đến đâu."

**2. Không có ngân sách training**
> "Tối thiểu 40h/người/năm cho security. Dev không được học thì không thể tự sửa lỗi."

**3. Security team siloed**
> "Để security team ngồi riêng, viết policy PDF, ném cho dev = thất bại chắc chắn."
> "Đúng: embed security engineer vào squad."

**4. Không executive sponsor**
> "DevSecOps cần 12–18 tháng để thấy ROI rõ. Không có VP/CTO bảo vệ, dự án chết sau 6 tháng."

**5. Bỏ qua Developer Experience**
> "Scan 30 phút mỗi PR = dev sẽ tắt scan. Scan phải < 5 phút, feedback rõ ràng."

**EXPERT INSIGHT:**
> Cả 5 đều chung một gốc: coi DevSecOps là dự án MUA TOOL, không phải thay đổi VĂN HÓA.

---

## SLIDE 27 · Roadmap 12 tháng [2:00]

> **B4 UPDATE:** Roadmap 4 pha — chi tiết, có số liệu.

**Lời nói:**
> "Lộ trình 4 pha — 12 tháng — $80–150k cho team 30 dev."

| Pha | Thời gian | Việc chính | Ngân sách |
|-----|-----------|------------|-----------|
| **P1** | 0–3 tháng | SCA + Secret scan + Training OWASP | ~$5k |
| **P2** | 3–6 tháng | SAST + Threat model + Security Champion | ~$15–30k |
| **P3** | 6–12 tháng | DAST + IaC + PaC + SBOM | ~$50–80k |
| **P4** | 12+ tháng | Runtime + Chaos + Bug bounty | ~$80–150k |

**P1 — Nền móng:**
> "Mục tiêu: NHÌN THẤY. Không thể bảo vệ thứ không đo được. Cài SCA + secret scan. Train OWASP Top 10 (4h/người)."

**P2 — Shift Left:**
> "SAST trên mọi PR. Threat modeling cho feature lớn. Chọn Security Champion mỗi squad."

**P3 — Tự động hóa:**
> "DAST trên staging. Container scan. IaC scan. Policy-as-Code. SBOM."

**P4 — Trưởng thành:**
> "Runtime (Falco). Chaos engineering. Bug bounty. Compliance tự động."

**KHI NÀO CHUYỂN:** Sau P4 — chậm lại, chuẩn bị cho Big Idea.

---

## SLIDE 28 · EPILOGUE — Big Idea [1:30]

> ⚠️ **B8 FIX:** Không nói "không an toàn = không tồn tại" — đổi thành "bảo mật yếu làm tăng rủi ro kinh doanh".

**Lời nói (giọng chậm, kết luận):**
> "Workshop hôm nay có thể tóm gọn trong 2 câu:"
> "DevOps cho chúng ta tốc độ. DevSecOps cho chúng ta quyền được đi nhanh."
> (dừng 2 giây)
> "$4.88 triệu mỗi vụ breach. 66% khách hàng bỏ đi. Đầu tư DevSecOps: chưa bằng 3%."
> "Đây không phải chi phí compliance. **Đây là đòn bẩy cạnh tranh**."
> "3 hành động tuần sau:"
> "Một — bật SCA + secret scan ở mọi repo."
> "Hai — tìm executive sponsor."
> "Ba — đặt KPI kết hợp: DORA + MTTR vuln."

**QUOTE KẾT:**
> Nếu thuyết trình bằng tiếng Anh: *"Speed without visibility is not agility — it's just faster failure."*

---

## SLIDE 29 · Q&A + Cảm ơn [3:00]

**Lời nói:**
> "Cảm ơn mọi người. Tôi sẵn sàng nhận câu hỏi."

**CÂU HỎI DỰ PHÒNG (nếu không ai hỏi):**
1. "Team bạn đang ở Level mấy trong maturity model?"
2. "Ai đã từng gặp scan lâu bị dev tắt — và giải pháp là gì?"
3. "Bạn nghĩ khó khăn lớn nhất khi áp dụng DevSecOps là gì?"

**NẾU BỊ HỎI VỀ CHI PHÍ:**
> "$80–150k cho team 30 dev. So với $4.88M một vụ breach — con số không đáng bàn."

**KẾT THÚC:**
> "Slide deck này, speaker script, và tài liệu tham khảo đều có trong repo. Scan QR để lấy."
> "Chúc mọi người một ngày tốt lành. Và nhớ: DevOps là tốc độ. DevSecOps là quyền được đi nhanh."

---

<!-- ═══════════════════════════════════════════════════════════════════════ -->
<!-- PHỤ LỤC — QUICK REFERENCE -->
<!-- ═══════════════════════════════════════════════════════════════════════ -->

# Phụ Lục: Quick Reference khi trình bày

## Key Data Points (cheat sheet)

| Số liệu | Giá trị | Nguồn | Ghi chú |
|---------|---------|-------|---------|
| Chi phí 1 vụ breach | $4.88M | IBM 2024 | Tăng 10% YoY |
| Fix prod vs IDE | 30–100× | NIST 2002 | Ước lượng |
| Elite deploy gap | ~127× | DORA 2024 | Elite vs Low |
| Elite failure rate | ~5× thấp hơn | DORA 2024 | |
| Khách hàng bỏ đi | 66% | PwC | Sau breach |
| DevSecOps investment | $80–150k/năm | Benchmark | Team 30 dev |
| % codebase là dependency | 80% | Snyk 2024 | |
| Project có CVE | 77% | Snyk 2024 | Trong dependency trực tiếp |
| Breach có yếu tố người | 68% | Verizon DBIR 2024 | Config sai, leak secret, phishing |

## 5 loại scan — khi nào dùng

| Loại | Stage | Ví dụ | Mức độ ưu tiên |
|------|-------|-------|----------------|
| SAST | Code/PR | Semgrep, CodeQL | **Cao** |
| SCA | Build/PR | Trivy, Snyk | **Critical** |
| DAST | Staging | OWASP ZAP, Burp | Trung bình |
| IAST | Staging/QA | Contrast | Thấp (nếu có budget) |
| IaC Scan | PR | Checkov, tfsec | **Cao** |

## Pipeline 7 Gate — command thật

| Gate | Tool | Command |
|------|------|---------|
| 1 | Gitleaks | `gitleaks detect --no-banner --redact` |
| 2 | Semgrep | `semgrep ci --config=auto --error` |
| 3 | Trivy | `trivy fs --severity HIGH,CRITICAL --exit-code 1 .` |
| 4 | Checkov | `checkov -d ./infra` |
| 4b | Conftest | `conftest test ./k8s --policy ./policies` |
| 5a | Trivy image | `trivy image --exit-code 1 $IMAGE` |
| 5b | Syft | `syft $IMAGE -o cyclonedx-json > sbom.json` |
| 5c | Cosign | `cosign sign --yes $IMAGE` |
| 6 | ArgoCD | `argocd app sync myapp && flagger canary promote` |
| 7 | Falco | `kubectl apply -f falco-rules.yaml` |

## Timing cheat sheet

```
[0:00]  Intro cinematic (2:30)
[2:30]  Slide 1-3: Cover, Hook, Agenda (3:45)
[6:15]  CH.I: CALMS, Lifecycle, DORA (4:30)
[10:45] CH.II: Gap, Business, Cases, Cost (6:00)
[16:45] CH.III: Definition, Pipeline, Compare (5:00)
[21:45] CH.IV: Scans, Pipeline, Compliance, KPI, Maturity (9:00)
[30:45] CH.V: Anti-patterns, Roadmap, Big Idea (4:00)
[34:45] Q&A (3:00)
[37:45] Kết thúc
```

---

*Generated: 2026-05-18 · Workshop: DevOps vs DevSecOps V2 · A Practitioner's Guide*
