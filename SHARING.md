# DevOps vs DevSecOps — Bản chia sẻ dễ hiểu

> Tài liệu kèm theo slide deck `devops-vs-devsecops.html` (21 slides, tiếng Việt). Viết cho cả lập trình viên và quản lý. Câu ngắn, ngôn ngữ thường ngày.

---

## 1. Vì sao buổi này?

Trong 5 năm qua, mỗi vụ tấn công lớn (SolarWinds, Log4Shell, Codecov) đều có một điểm chung: **lỗ hổng lọt qua pipeline CI/CD mà không ai chặn**. Team có DevOps tốt vẫn bị thủng. Lý do: **tốc độ deploy tăng, nhưng bảo mật vẫn ở cuối line**.

DevSecOps trả lời 1 câu hỏi: **làm sao bảo mật chạy cùng tốc độ với deploy, thay vì kéo chậm lại?**

## 2. DevOps là gì? (Nhắc lại nhanh)

DevOps = **Dev + Ops cùng đội**, tự động hóa từ commit đến production.

**4 trụ cột (CALMS)** — đặt bởi Damon Edwards và John Willis:
- **C**ulture: cùng chịu trách nhiệm, không đổ lỗi
- **A**utomation: pipeline thay tay
- **L**ean: làm việc nhỏ, lặp nhanh
- **M**easurement: đo bằng DORA metrics
- **S**haring: chia sẻ kiến thức, không silo

**4 DORA metrics** đo sức khỏe team:
- Deployment frequency (deploy bao nhiêu lần/ngày)
- Lead time (commit → prod mất bao lâu)
- MTTR (gặp sự cố, sửa trong bao lâu)
- Change failure rate (% deploy gây sự cố)

Theo DORA State of DevOps 2024, team Elite deploy nhiều hơn ~127 lần và change-failure thấp hơn ~5 lần so với team Low.

## 3. DevSecOps là gì? (Phần mới)

**DevSecOps = DevOps + Security ở mọi bước, do cả team chịu**.

Không phải "DevOps + mua thêm scan tool". Đây là điểm 90% người hiểu sai.

3 nguyên tắc lõi:
1. **Shift Left** — bảo mật vào sớm (IDE, pre-commit), không chờ pen-test cuối
2. **Security as Code** — chính sách viết bằng code, tự kiểm tra (OPA, Conftest)
3. **Shared Responsibility** — dev sửa code, security team **coach** (không phải **gatekeeper**)

## 4. Khác biệt cốt lõi (1 bảng)

| | DevOps | DevSecOps |
|---|---|---|
| Mục tiêu | Deploy nhanh, ổn định | Deploy nhanh + an toàn |
| Bảo mật xuất hiện | Cuối pipeline (audit, pen-test) | Mọi bước (commit → runtime) |
| Ai chịu trách nhiệm? | Security team | **Cả team, dẫn dắt bởi dev** |
| Tool | Jenkins, Docker, K8s, Prometheus | + Semgrep, Trivy, OPA, Cosign, Falco |
| Văn hóa | Dev + Ops cộng tác | + Sec, Compliance, Legal |
| Compliance | Làm khi audit gọi | Liên tục, tự động |

## 5. Vì sao phải làm NGAY? (Business case có số)

- **$4.88 triệu USD** — chi phí trung bình 1 vụ data breach 2024 (IBM Cost of a Data Breach 2024)
- **30–100×** — fix bug ở production tốn nhiều hơn fix ở design (NIST 2002). Bug security lọt prod ≈ **$7,600**; bắt từ IDE ≈ **$80**.
- **66%** khách hàng không quay lại sau khi công ty bị lộ dữ liệu (PwC)
- **77%** dự án có ít nhất 1 lỗ hổng trong dependency trực tiếp (Snyk 2024)
- **68%** vụ breach có yếu tố con người: cấu hình sai, leak secret, click phishing (Verizon DBIR 2024)

Đầu tư DevSecOps tử tế cho team 30 dev tốn ~$80–150k/năm. **Chưa bằng 3% chi phí 1 vụ breach.**

## 6. 4 loại quét bảo mật — Khi nào dùng cái nào?

| Loại | Quét cái gì | Khi nào | Tool ví dụ |
|---|---|---|---|
| **SAST** (static) | Source code lúc build — SQLi, XSS, secret hardcode | Trên mọi PR | Semgrep, SonarQube, CodeQL |
| **SCA** | Thư viện third-party — CVE đã biết | PR + nightly | Snyk, Trivy, Dependabot |
| **DAST** | App đang chạy, như hacker từ ngoài | Staging | OWASP ZAP, Burp |
| **IAST** | App đang chạy, có agent bên trong — chính xác hơn DAST | Staging/QA | Contrast Security |
| **IaC scan** | Terraform, K8s YAML — misconfig | Trên mọi PR | Checkov, tfsec, Kyverno |

Bổ sung quan trọng: **SBOM** (CycloneDX/SPDX) — danh mục mọi component trong build. Lần sau có Log4Shell, bạn search SBOM **5 phút**, không phải 5 ngày.

## 7. Pipeline DevSecOps mẫu (có security gate mỗi bước)

```yaml
# .gitlab-ci.yml
stages: [pre-commit, security, package, deploy, runtime]

secret-scan:        # gate 1: chặn leak secret từ commit
  stage: pre-commit
  script: [ "gitleaks detect --no-banner --redact" ]

sast:               # gate 2: quét source code tĩnh
  stage: security
  script: [ "semgrep ci --config=auto --error" ]

sca:                # gate 3: quét dependency CVE
  stage: security
  script: [ "trivy fs --severity HIGH,CRITICAL --exit-code 1 ." ]

iac-policy:         # gate 4: quét Terraform + check OPA policy
  stage: security
  script:
    - checkov -d ./infra
    - conftest test ./k8s --policy ./policies

image-sign-sbom:    # gate 5: scan image, sinh SBOM, ký Cosign
  stage: package
  script:
    - trivy image --exit-code 1 $IMAGE
    - syft $IMAGE -o cyclonedx-json > sbom.json
    - cosign sign --yes $IMAGE

deploy-canary:      # gate 6: canary 10%, auto-rollback nếu SLO vỡ
  stage: deploy
  script: [ "argocd app sync myapp", "flagger canary promote" ]

runtime-defense:    # gate 7: Falco bắt bất thường runtime
  stage: runtime
  script: [ "kubectl apply -f falco-rules.yaml" ]
```

**Nguyên tắc vàng:** mỗi gate `exit 1` khi gặp HIGH/CRITICAL. **Fail fast, fix early.**

Lưu ý thực tế: scan phải chạy **dưới 5 phút** hoặc song song. Nếu PR chờ 30 phút, dev sẽ tự tắt scan.

## 8. Lộ trình 12 tháng (cho manager)

| Pha | Thời gian | Việc chính | Đo bằng |
|---|---|---|---|
| **P1 — Nền móng** | 0–3 tháng | SCA (Snyk/Dependabot), secret scan (Gitleaks), training OWASP Top 10 (4h/người) | % repo có SCA, số leak/tháng |
| **P2 — Shift Left** | 3–6 tháng | SAST (Semgrep) trên PR, threat modeling cho feature lớn, chọn Security Champion mỗi squad | % PR có SAST gate, số threat model/quý |
| **P3 — Tự động hóa** | 6–12 tháng | DAST staging, container scan (Trivy), IaC scan (Checkov), Policy-as-Code (OPA) | MTTR vuln, escape rate, % pipeline có gate |
| **P4 — Trưởng thành** | 12+ tháng | Runtime (Falco), chaos security, bug bounty, compliance tự động (SOC2/ISO27001) | DORA + security KPI, audit pass rate |

Ngân sách team 30 dev: P1 ~$5k/năm (tool free + training). P4 ~$80–150k/năm.

## 9. 6 KPI lãnh đạo cần xem

| KPI | Tốt là | Ghi chú |
|---|---|---|
| MTTR cho vuln critical | < 7 ngày | < 24h cho zero-day |
| % pipeline có security gate | > 90% | Không exception lâu dài |
| Mean Time to Detect (MTTD) | < 1 giờ | Phải có log + alert |
| Escape rate (vuln lọt prod) | < 5% | vuln tìm ở prod / tổng vuln |
| Deployment frequency | Hàng ngày+ | **Phải TĂNG** sau DevSecOps |
| Lead time for changes | < 1 ngày | Commit → prod |

**Quy tắc:** theo dõi **đồng thời** toc độ (DORA) và an toàn (security KPI). Nếu security kéo chậm tốc độ — đang làm sai.

## 10. 5 cách giết chết DevSecOps (anti-pattern)

1. **Mua tool thay vì đổi process.** Tool = 20%, process + người = 80%.
2. **Không có ngân sách training.** Tối thiểu **40h/người/năm** cho security.
3. **Security team siloed.** Để security ngồi riêng, viết policy, ném cho dev = thất bại. Đúng: **embed** security engineer vào squad.
4. **Không có executive sponsor.** DevSecOps cần 12–18 tháng để thấy ROI rõ. Không có VP/CTO bảo vệ, dự án chết sau 6 tháng.
5. **Bỏ qua developer experience.** Scan 30 phút mỗi PR = dev sẽ tắt scan. Phải < 5 phút.

## 11. Checklist tự audit (8 câu Có/Không)

1. Pipeline có **chặn merge/deploy** khi phát hiện CVE HIGH/CRITICAL? (không phải chỉ cảnh báo)
2. Mọi repo đều có **SCA** quét dependency tự động trên mỗi PR?
3. Team có làm **threat model** cho feature mới **trước khi viết code**?
4. Developer có thể tự fix finding bảo mật **mà không cần** chờ security team duyệt?
5. Có **SBOM** (CycloneDX/SPDX) cho mỗi release production?
6. Có **secret scanning** ở pre-commit và CI?
7. Có **runtime monitoring** (Falco/Wazuh) phát hiện bất thường ở prod?
8. Có quy trình patch CVE critical **trong dưới 72 giờ**?

**Trả lời "Có" < 4 câu:** team mới là DevOps + 1 tool bolt-on, chưa phải DevSecOps thật.

## 12. Compliance — Đặc biệt cho Việt Nam

3 quy định **phải biết**:

1. **Nghị định 13/2023/NĐ-CP** — bảo vệ dữ liệu cá nhân (hiệu lực 01/07/2023). Áp dụng cho **mọi** công ty xử lý dữ liệu người dùng VN. Yêu cầu DPIA và **thông báo vi phạm trong 72 giờ**.
2. **PCI-DSS v4.0** — nếu hệ thống chạm dữ liệu thẻ. Yêu cầu rõ về SAST/SCA và quản lý lỗ hổng.
3. **ISO/IEC 27001:2022** — chuẩn quốc tế khách hàng B2B hay yêu cầu. Annex A.14 nói về phát triển an toàn.

(GDPR và SOC 2: thêm nếu phục vụ khách EU/Mỹ.)

## 13. Tóm tắt 30 giây cho sếp

DevSecOps **không làm chậm team — nó làm team đi nhanh hơn một cách an toàn.**

1 vụ breach trung bình tốn **$4.88 triệu**. Bug security sửa ở prod đắt gấp **30–100 lần** bắt ở IDE. Đầu tư DevSecOps cho team 30 dev: **$80–150k/năm** — chưa bằng **3%** chi phí 1 vụ breach. Team trưởng thành DevSecOps deploy **nhiều hơn 46×** và lead time ngắn hơn **440×** (DORA).

Đây không phải chi phí compliance. **Đây là đòn bẩy cạnh tranh.**

Hành động tuần sau:
1. Đặt **executive sponsor**
2. Bật **SCA + secret scan** ở mọi repo (P1)
3. Đặt **KPI kết hợp**: tốc độ (DORA) + an toàn (MTTR vuln)

## 14. Tham khảo

- IBM Cost of a Data Breach Report 2024
- Verizon Data Breach Investigations Report (DBIR) 2024
- Google Cloud DORA State of DevOps 2024
- Snyk State of Open Source Security 2024
- GitLab Global DevSecOps Report 2024
- NIST SP 800-204D, SP 800-218 (SSDF)
- OWASP Top 10
- Nghị định 13/2023/NĐ-CP (Việt Nam)
