# Review Slide DevOps vs DevSecOps — Goc nhin Manager / Business

Tac gia: Engineering Manager Reviewer
Doi tuong: lanh dao, truong nhom, PM cua audience noi tieng Viet

---

## 1. Business case — Vi sao lanh dao phai quan tam?

Slide hien tai keu goi cam xuc tot (Log4Shell) nhung **thieu con so tien**. De nghi them mot slide "Tien dau?" voi cac so sau:

- **Chi phi 1 vu data breach trung binh: 4.88 trieu USD** (IBM Cost of a Data Breach 2024). Cong ty co AI + automation security tiet kiem **2.22 trieu USD** moi vu.
- **Sua bug o giai doan production dat gap 30–100 lan** so voi sua o giai doan design/code (NIST, IBM Systems Sciences Institute). 1 bug security lot ra production = **~7,600 USD**; bat tu IDE = **~80 USD**.
- **Time-to-market**: team DevSecOps truong thanh deploy nhanh hon **46 lan** va lead time ngan hon **440 lan** so voi team thap (DORA State of DevOps).
- **Niem tin khach hang**: **66% nguoi dung khong quay lai** sau khi cong ty bi lo du lieu (PwC). Co phieu cong ty bi breach giam trung binh **7,5% trong 14 ngay**.

Goi y: nhet 4 con so nay vao slide 6 (security gap) duoi dang stat card mau am/rose.

---

## 2. Tac dong len team & van hoa

DevSecOps **khong phai mua tool**, ma la **doi cach lam viec**.

- **Quyen so huu security**: chuyen tu "security team chiu" sang **"developer chiu, security team enable"**. Security tro thanh **coach**, khong phai **gatekeeper**.
- **Avoid blocker**: dat **SLA phan hoi cua security team** (vi du: review threat model trong 48h, trieage finding trong 24h). Khong co SLA = security thanh nut that co chai.
- **Champions model**: moi squad chon 1 **Security Champion** (dev, khong phai security). Hop 2 tuan 1 lan. Re hon thue them security engineer 5 lan.
- **Tam ly**: dev so bi mang khi tool quet ra loi. Giai phap: **noisy finding bi tat mac dinh**, chi bat khi confidence cao. Khong bao gio xu phat ca nhan vi vuln.

Slide 9 (comparison) nen them mot dong: **"Ai chiu trach nhiem security?"** — DevOps: security team. DevSecOps: **ca team, dan dau boi dev**.

---

## 3. Lo trinh trien khai 4 giai doan

| Giai doan | Thoi gian | Lam gi | Do bang gi |
|---|---|---|---|
| **P1 — Nen mong** | 0–3 thang | Bat **SCA** (Snyk/Dependabot), **secret scanning** (Gitleaks), training OWASP Top 10 cho toan team (4h) | % repo co SCA, so secret leak/thang |
| **P2 — Shift Left** | 3–6 thang | Them **SAST** (SonarQube/Semgrep) vao PR, threat modeling cho feature lon, chon Security Champion | % PR co SAST gate, so threat model/quy |
| **P3 — Tu dong hoa** | 6–12 thang | **DAST** trong staging, **container scan** (Trivy), **IaC scan** (Checkov), policy-as-code (OPA) | MTTR vuln, escape rate, % pipeline co security gate |
| **P4 — Truong thanh** | 12+ thang | **Runtime protection** (Falco), chaos security testing, bug bounty, compliance tu dong (SOC2/ISO) | DORA metrics + security KPI, audit pass rate |

**Ngan sach uoc tinh** (team 30 dev): P1 ~5k USD/nam (chu yeu free tool + training). P4 ~80–150k USD/nam.

Slide 11 hien chi co "30-60-90 day plan" — qua ngan. De nghi mo rong thanh **roadmap 12 thang**.

---

## 4. 6 KPI lanh dao can xem

| KPI | Tot la | Ghi chu |
|---|---|---|
| **MTTR cho vuln critical** | < 7 ngay | < 24h cho zero-day |
| **% pipeline co security gate** | > 90% | Khong co exception lau dai |
| **Mean Time to Detect (MTTD)** | < 1 gio | Phai co log + alert |
| **Escape rate** (vuln lot ra prod) | < 5% | So vuln tim thay o prod / tong so vuln |
| **Deployment frequency** | Hang ngay+ | Phai **TANG** sau khi co DevSecOps, khong duoc giam |
| **Lead time for changes** | < 1 ngay | Tu commit den prod |

Quan trong: **deployment frequency va lead time PHAI duoc theo doi cung luc** voi security KPI. Neu security keo cham toc do — la dang lam sai.

---

## 5. 5 sai lam pho bien cua manager

1. **Coi DevSecOps la mua tool**. Mua 5 tool ve khong ai dung. Tool chi la 20%, **process + nguoi la 80%**.
2. **Khong co ngan sach training**. Bat dev "tu hoc security" la khong fair. Toi thieu **40h/nguoi/nam** cho security training.
3. **Security team siloed**. De security team ngoi rieng, viet policy roi nem cho dev. Dung: **embed** security engineer vao squad.
4. **Khong co executive sponsor**. DevSecOps doi 12-18 thang moi co ROI ro. Khong co VP/CTO bao ve, du an chet sau 6 thang.
5. **Bo qua developer experience**. Bat dev cho 30 phut moi PR vi security scan = dev se tat scan. **Scan phai < 5 phut** hoac chay song song.

De nghi them 1 slide moi: **"5 cach giet chet DevSecOps"** (anti-pattern style) — manager se nho lau hon.

---

## 6. Executive Summary (30 giay)

DevSecOps **khong lam cham team — no lam team di nhanh hon mot cach an toan**. Mot vu breach trung binh ton 4,88 trieu USD; mot bug security sua o production dat gap 30-100 lan so voi bat o IDE. Dau tu DevSecOps (tool + training + culture) ton khoang 80-150k USD/nam cho team 30 dev — tuc **chua bang 3% chi phi cua mot vu breach duy nhat**. Quan trong hon: team truong thanh DevSecOps deploy nhanh hon 46 lan va co lead time ngan hon 440 lan. Day khong phai chi phi compliance — **day la don bay canh tranh**. Hanh dong: dat **executive sponsor**, ngan sach training, va KPI ket hop ca **toc do (DORA)** va **an toan (MTTR vuln)**. Bat dau tuan sau — khong can du an 1 trieu USD.

---

## Tom tat de xuat sua slide

- **Slide 6**: them 4 stat card tien ($4.88M, 30-100x, 46x, 66%)
- **Slide 9 (comparison)**: them dong "Ai chiu trach nhiem security?"
- **Slide 11**: mo rong 90-day plan thanh roadmap 12 thang (4 giai doan)
- **Them slide moi**: "5 cach giet chet DevSecOps" (anti-pattern cho manager)
- **Them slide moi**: KPI dashboard cho leadership (6 KPI o tren)
