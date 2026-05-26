# Review kỹ thuật: DevOps vs DevSecOps

Người review: Senior DevOps Engineer
Đối tượng: khán giả kỹ thuật nói tiếng Việt

---

## 1. Những điểm slide làm đúng

- Nhấn mạnh DevOps là vấn đề **văn hóa**, không phải chỉ là tool. Điểm hay nhiều slide khác bỏ qua.
- Trích **CALMS** và **DORA 4 metrics** (deploy frequency, lead time, MTTR, change failure rate) - chuẩn ngành.
- Case study **SolarWinds, Log4Shell, Codecov** rất thật, minh họa supply chain risk rõ ràng.
- Phân biệt **SAST / DAST / SCA / IaC scan** chính xác, ví dụ tool đúng.
- Roadmap 90 ngày có **SBOM, Cosign, OPA/Conftest, Falco** - rất sát thực tế.
- Câu "Security là enabler, không phải gate-keeper" đúng tinh thần DevSecOps hiện đại.

## 2. Chỗ kỹ thuật chưa chính xác / quá đơn giản

- **Số liệu DORA**: slide ghi "Elite vs Low: 973x, 6570x". Đây là DORA 2021. Báo cáo 2023 đã đổi cách đo, bỏ tier "Elite vs Low" cũ. Nên ghi rõ năm để khỏi hiểu sai.
- **Đường cong 1-6-15-30-100x của IBM**: nghiên cứu từ thập niên 1980, Laurent Bossavit đã chỉ ra không có dữ liệu gốc rõ ràng. Dùng làm ẩn dụ thì OK, đừng coi là "fact" tuyệt đối.
- **"Pipeline xanh = code an toàn"** trong story Log4Shell: kể cả có SCA scan, Log4Shell vẫn lọt vì lúc đó **chưa có CVE**. SCA chỉ bắt CVE **đã biết**. Đây là lý do cần **SBOM** để tra cứu sau khi CVE công bố - cần nói rõ điều này.
- **DAST**: slide mô tả "quét như attacker" nhưng thiếu giới hạn - DAST hay miss authenticated flows và logic flaw. Nên bổ sung **IAST** hoặc **fuzzing**.
- **Cosign + SBOM** đặt chung một stage hơi gộp. Ký artifact (signing) và sinh SBOM là 2 việc khác nhau, dù bổ sung nhau.
- Slide ghi DevSecOps "Continuous compliance · tự động" nhưng chưa nhắc cách thực hiện - đây chính là chỗ **Policy-as-Code (OPA)** vào.

## 3. Top 5 khái niệm còn thiếu phải nói

1. **GitOps**: hạ tầng và deploy mô tả bằng Git, mọi thay đổi đi qua PR, có thể audit và rollback dễ. Tool: **ArgoCD, Flux**.
2. **Observability (metrics + logs + traces)**: slide có Prometheus nhưng thiếu tracing và logging. Đây là 3 trụ cột để debug production. Tool: **OpenTelemetry, Grafana, Loki, Tempo**.
3. **Progressive delivery - Blue/Green vs Canary**: deploy từ từ, rollback nhanh, giảm blast radius khi có lỗi. Tool: **Argo Rollouts, Flagger**.
4. **Secret management**: không bao giờ hardcode secret hay đẩy vào env file. Tool: **HashiCorp Vault, AWS Secrets Manager, External Secrets Operator**.
5. **SLO + Error Budget**: cách lượng hóa "đủ tốt" để cân bằng tốc độ deploy vs ổn định. Tool: **Nobl9, Sloth, Prometheus + Grafana**.

## 4. Top 6 practice DevSecOps cần thêm

1. **SAST** (Static): quét source code lúc build, tìm SQLi/XSS/secret hardcode. Tool: **Semgrep, SonarQube, CodeQL**.
2. **SCA** (Software Composition Analysis): quét thư viện third-party tìm CVE đã biết. Quan trọng nhất vì 70-80% code app là dependency. Tool: **Snyk, Trivy, Dependabot**.
3. **DAST + IAST**: DAST tấn công app đang chạy như hacker từ bên ngoài; IAST gắn agent vào app để bắt lỗ hổng runtime với độ chính xác cao hơn, ít false positive. Tool: **OWASP ZAP (DAST), Contrast Security (IAST)**.
4. **Policy-as-Code (OPA)**: viết quy tắc bảo mật và compliance bằng code, pipeline tự kiểm tra (ví dụ "không pod nào được chạy root", "mọi S3 bucket phải bật encryption"). Tool: **OPA Gatekeeper, Kyverno, Conftest**.
5. **Supply chain security (SLSA + signed commits)**: SLSA là framework chứng minh artifact đến từ pipeline tin cậy; ký commit chống giả mạo lịch sử Git. Tool: **Sigstore Cosign, in-toto, GPG/SSH commit signing**.
6. **Container scanning + SBOM**: quét image trước khi push registry, sinh SBOM (CycloneDX/SPDX) để biết bên trong có gì - khi Log4Shell tiếp theo xảy ra, bạn search SBOM trong 5 phút thay vì 5 ngày. Tool: **Trivy, Grype, Syft (sinh SBOM)**.

## 5. Pipeline mẫu DevSecOps có security gate ở mỗi stage

```yaml
# .gitlab-ci.yml - DevSecOps pipeline thật, security gate ở mỗi stage
stages: [pre-commit, security, package, deploy, runtime]

secret-scan:        # gate 1: chặn leak secret ngay từ commit
  stage: pre-commit
  script: [ "gitleaks detect --no-banner --redact" ]

sast:               # gate 2: quét source code tĩnh
  stage: security
  script: [ "semgrep ci --config=auto --error" ]

sca:                # gate 3: quét dependency CVE
  stage: security
  script: [ "trivy fs --severity HIGH,CRITICAL --exit-code 1 ." ]

iac-policy:         # gate 4: quét Terraform + check policy OPA
  stage: security
  script:
    - checkov -d ./infra
    - conftest test ./k8s --policy ./policies

image-sign-sbom:    # gate 5: scan image, sinh SBOM, ký bằng Cosign
  stage: package
  script:
    - trivy image --exit-code 1 $IMAGE
    - syft $IMAGE -o cyclonedx-json > sbom.json
    - cosign sign --yes $IMAGE

deploy-canary:      # gate 6: canary 10% traffic, auto-rollback nếu SLO vỡ
  stage: deploy
  script: [ "argocd app sync myapp", "flagger canary promote" ]

runtime-defense:    # gate 7: Falco bắt bất thường lúc đang chạy
  stage: runtime
  script: [ "kubectl apply -f falco-rules.yaml" ]
```

**Nguyên tắc vàng**: mỗi gate `exit 1` khi gặp HIGH/CRITICAL - **fail fast, fix early**. Đó mới đúng tinh thần shift-left.
