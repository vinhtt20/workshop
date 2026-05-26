# DevOps vs DevSecOps — Câu Đố Kỹ Thuật (Technical Deep Dive)

> Dành cho audience đã có kinh nghiệm DevOps. Không phải đố vui — đố **tư duy**.

---

## ⚡ Câu 1: "Exit 1 chặn được gì?"

> *Độ khó: ★★★★☆ | Lừa nhất workshop*

**Đề:** Anh em DevOps trong phòng — tôi có pipeline security gate thế này:

```yaml
sast:
  stage: security
  script:
    - semgrep ci --config=auto --error
```

Flag `--error` làm semgrep `exit 1` nếu tìm thấy finding. 

**Câu hỏi:** Khi semgrep `exit 1`, pipeline fail. Chuyện gì xảy ra tiếp theo?

**A.** Developer không thể merge. PR bị block.  
**B.** Developer chạy `git push --force` qua được.  
**C.** Developer thêm `|| true` vào pipeline YAML, PR vẫn xanh.  
**D.** Security team nhận được alert.

.  
.  
.  
.  
.  

**Đáp án đúng: C ✅ — và đây là lý do DevSecOps thất bại ở 90% công ty.**

Khi scan chặn deploy, dev không sửa lỗi — dev **tắt scan**. Thêm `|| true` hoặc `allow_failure: true`. Pipeline vẫn xanh, không ai biết.

**Bài học thật:**
> Kỹ thuật (`exit 1`) không giải quyết vấn đề con người. Nếu dev không được train để hiểu và sửa findings, họ sẽ bypass gate. 
> **Phải có triage process + fix SLA trước khi block merge.**

---

## ⚡ Câu 2: "Image đã scan vẫn bị hack — tại sao?"

> *Độ khó: ★★★★☆ | Câu này từng là real incident*

**Đề:** Team bạn build image, scan bằng Trivy, không có CRITICAL/HIGH. Deploy lên K8s. 
2 tuần sau — image đó bị khai thác.

**Câu hỏi:** Chuyện gì đã xảy ra?

.  
.  
.  
.  
.  

**Đáp án:**

**1. Scan ở build time ≠ runtime state.** Image scan hôm qua không có CVE. Hôm nay CVE mới được công bố (**zero-day**). Image vẫn ở đó, nhưng không ai re-scan.

**2. Base image không được rebuild.** Anh em build image từ `node:18-alpine`. Scan lúc đó OK. Nhưng base image `node:18-alpine` có CVE mới — image của bạn vẫn dùng layer cũ.

**3. Dependency bị nhiễm sau.** SBOM lúc build sạch. Nhưng container runtime download thêm package (apt-get install vào runtime layer).

**Bài học thật:**
> Scan 1 lần = không đủ. Phải có:
> - **Nightly scan** — quét lại tất cả image đang chạy
> - **Base image auto-rebuild** — Dependabot/Renovate cho Dockerfile
> - **Runtime monitoring** — Falco bắt behavior bất thường

---

## ⚡ Câu 3: "OPA Rego — câu 1 dòng 1 triệu $"

> *Độ khó: ★★★★★ | Dành cho ai thực sự làm Policy-as-Code*

**Đề:** Một team viết OPA policy GateKeeper cho K8s:

```rego
# NGUY HIỂM — không bao giờ viết thế này trong production
deny[msg] {
  input.request.kind.kind == "Pod"
  not input.request.object.spec.containers[_].securityContext.runAsNonRoot
  msg := "Container không chạy non-root"
}
```

**Câu hỏi:** Policy này có 1 lỗ hổng logic. Tìm nó?

.  
.  
.  
.  
.  

**Đáp án:** `[_]` — dùng **wildcard không kiểm tra initContainers**.

Kẻ tấn công tạo Pod với **initContainer** chạy root — policy không bắt vì chỉ scan `containers`, không scan `initContainers`. 

**Fix:** 
```rego
# check containers và initContainers
all_containers := concat("", [
  [c | c := input.request.object.spec.containers[_]],
  [c | c := input.request.object.spec.initContainers[_]],
])
```

**Bài học thật:**
> Policy-as-Code rất mạnh — nhưng **Rego bugs cực kỳ tinh vi**. Một `[_]` sai làm policy silent fail. Không có log, không có alert — attacker vẫn vào.
> 
> **Lesson:** Mọi OPA policy phải có **unit test**. 
> ```rego
> test_container_non_root {
>   deny with input as {"request": {"kind": {"kind": "Pod"}, "object": {"spec": {"initContainers": [{"securityContext": {"runAsNonRoot": false}}]}}}}
> }
> ```

---

## ⚡ Câu 4: "Cái bẫy Cosign"

> *Độ khó: ★★★☆☆ | Lỗi mà cả startup từng mắc*

**Đề:** Team bạn implement image signing với Cosign:

```bash
cosign sign --key cosign.key $IMAGE
# Sign thành công ✅
```

Sau đó verify trước deploy:

```bash
cosign verify --key cosign.pub $IMAGE
# Verify thành công ✅
```

**Câu hỏi:** Mọi thứ OK? Hay còn lỗ hổng?

.  
.  
.  
.  
.  

**Đáp án:** **Chưa. Còn 1 lỗ hổng: cái gì sign cái gì?**

Câu lệnh trên **sign image tag** (`myapp:latest`), **không sign digest** (`myapp@sha256:abc...`).

Quy trình tấn công:
1. Attacker push `myapp:latest` với digest `sha256:evil` lên registry
2. Server pull tag `latest` trước khi pull signed digest
3. Server chạy `cosign verify` — nhưng **signed digest vs pulled digest khác nhau**

**Fix:**
```bash
# Luôn sign + deploy bằng digest, không bằng tag
cosign sign --key cosign.key $IMAGE_DIGEST
cosign verify --key cosign.pub $IMAGE_DIGEST
```

**Bài học thật:**
> Tag là mutable. Digest là immutable. 
> Sign tag = sign thinh thích. Sign digest = sign sự thật.

---

## ⚡ Câu 5: "MTTR < 7 ngày — cái bẫy KPI"

> *Độ khó: ★★★★☆ | Manager nào cũng mắc*

**Đề:** Team bạn đặt KPI "MTTR cho critical vulnerability < 7 ngày". 
Tháng đầu: 5.8 ngày. Team vui vì đạt KPI.

**Câu hỏi:** Sai ở đâu?

.  
.  
.  
.  
.  

**Đáp án:** **Trung bình cộng (mean) che giấu outlier.**

Thực tế:
- 10 vuln: 7 cái fix trong **2 ngày**
- 1 vuln: fix trong **6 ngày**  
- 1 vuln: fix trong **10 ngày** — nhưng ai cũng bỏ qua vì mean vẫn < 7

**Cách đo đúng:**
> Dùng **P95** (95% số vuln được fix trong bao lâu) hoặc **max**. 
> MTTR mean = self-deception.
> **"Averages hide distributions. Always measure the tail."**

---

## ⚡ Câu 6: "Giữa 5 loại scan — đây là cái nào?"

> *Độ khó: ★★★☆☆ | Đố mẹo kỹ thuật*

**Đề:** Đang chạy một loại security scan. Kết quả:

```
HIGH: CVE-2024-21626 - runc process.cwd information disclosure
Path:  →  /usr/local/lib/python3.11/site-packages/ (transitive)
Fix:   upgrade runc ≥ 1.1.12
```

**Câu hỏi:** Đây là kết quả của SAST, SCA, DAST, IAST, hay IaC scan?

.  
.  
.  
.  
.  

**Đáp án:** **SCA** — runc là dependency của Docker/container runtime, được phát hiện qua quét dependency tree, không phải source code. "transitive" là keyword.

> **Phân biệt:** SAST tìm lỗi do bạn viết. SCA tìm lỗi từ thư viện bạn dùng. DAST tìm khi app đang chạy.

---

## ⚡ Câu 7: "Pipeline của startup — improv nào?"

> *Độ khó: ★★★★☆ | Tình huống thực tế*

**Đề:** Startup 15 dev. CTO bảo: "Implement DevSecOps. Budget: $0. Tool: open-source."

Team bạn có:
- GitHub (free)
- 1 server 8GB RAM
- Docker Compose

**Câu hỏi:** Trong 1 sprint (2 tuần), bạn implement những gì? Thứ tự ưu tiên?

.  
.  
.  
.  
.  

**Đáp án khung:**

**Tuần 1 (bắt buộc, $0):**
1. **Secret scan**: Dependabot secrets scanning (GitHub built-in, free)
2. **SCA**: Dependabot alerts + `trivy fs .` trong CI (free, chạy < 2 phút)
3. **GitHub branch protection**: block merge nếu Dependabot CRAZY HIGH

**Tuần 2 (nếu còn thời gian):**
4. **SAST**: Semgrep community edition (`semgrep --config=auto`)
5. **IaC scan**: Checkov cho Terraform files

**KHÔNG làm trong sprint này:**
- DAST (cần staging environment)
- Container scanning (chưa có container)
- Policy-as-Code (quá sớm)
- Image signing (chưa cần)

**Nguyên tắc:**
> P1 = NHÌN THẤY (SCA + secret scan). Sau đó mới đến chặn (SAST + policy). 
> Không thể bảo vệ thứ không đo được.

---

## Tổng kết: 7 câu đố cho technical audience

| # | Keyword | Lĩnh vực | Phút | Hiệu ứng |
|---|---------|----------|------|----------|
| 1 | `exit 1` bypass | Pipeline / Human factor | 2 | 😱 |
| 2 | Image re-scan | Container security | 2 | 🤔 |
| 3 | OPA Rego `[_]` | Policy-as-Code | 3 | 🤯 |
| 4 | Cosign tag vs digest | Supply chain | 2 | 😳 |
| 5 | MTTR mean vs P95 | KPI / Metrics | 1 | 🧐 |
| 6 | SCA vs SAST path | Scan types | 1 | 💡 |
| 7 | Pipeline ưu tiên | Architecture | 3 | 🛠️ |

---

*Thiết kế cho workshop DevOps vs DevSecOps V2 — Technical audience · Không cần slide, chỉ hỏi miệng*
