#!/usr/bin/env python3
"""Generate speaker script PDF for DevOps vs DevSecOps workshop."""

from fpdf import FPDF

ARIAL_UNI = "/Library/Fonts/Arial Unicode.ttf"

class SpeakerPDF(FPDF):
    def __init__(self):
        super().__init__("P", "mm", "A4")
        self.add_font("F", "", ARIAL_UNI, uni=True)
        self.add_font("F", "B", ARIAL_UNI, uni=True)
        self.used = "F"

    def header(self):
        if self.page_no() <= 1:
            return
        self.set_font(self.used, "B", 7)
        self.set_text_color(120, 120, 120)
        self.cell(0, 4, "DEVOPS VS DEVSECOPS  SPEAKER SCRIPT", align="L")
        self.cell(0, 4, "p. %s" % self.page_no(), align="R", new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(200, 200, 200)
        self.line(10, 14, 200, 14)
        self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font(self.used, "", 6)
        self.set_text_color(160, 160, 160)
        self.cell(0, 10, "Confidential  Speaker Script  A Practitioner's Guide", align="C")

    def section(self, num, label, timing, speaking_points):
        self.slide_title(num, label, timing)
        for kind, text in speaking_points:
            if kind == "say":
                self.speaking_text("NOI DUNG:", text)
            elif kind == "key":
                self.key_msg(text)
            elif kind == "note":
                self.speaker_note(text)
            elif kind == "tip":
                self.tip_box("CHUYEN TIEP:", text)

    def slide_title(self, num, label, timing):
        self.set_font(self.used, "B", 11)
        self.set_text_color(20, 60, 120)
        self.cell(0, 6, "SLIDE %s  |  %s" % (num, label), new_x="LMARGIN", new_y="NEXT")
        self.set_font(self.used, "B", 8)
        self.set_text_color(180, 100, 40)
        self.cell(0, 5, "[%s]" % timing, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(20, 60, 120)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(2)

    def speaking_text(self, label, text):
        self.set_font(self.used, "B", 9)
        self.set_text_color(40, 40, 40)
        self.cell(0, 5, label, new_x="LMARGIN", new_y="NEXT")
        self.set_font(self.used, "", 9)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 4.8, text)
        self.ln(1)

    def tip_box(self, icon, text):
        self.set_fill_color(245, 245, 255)
        self.set_draw_color(100, 130, 200)
        self.set_font(self.used, "", 8)
        self.set_text_color(60, 60, 80)
        self.multi_cell(0, 4.5, "%s %s" % (icon, text), fill=True)
        self.ln(2)

    def key_msg(self, text):
        self.set_font(self.used, "B", 9)
        self.set_text_color(180, 50, 50)
        self.multi_cell(0, 5, "KEY MESSAGE: %s" % text)
        self.ln(1)

    def speaker_note(self, text):
        self.set_font(self.used, "", 8)
        self.set_text_color(100, 100, 100)
        self.multi_cell(0, 4, "[Speaker Note: %s]" % text)
        self.ln(1)


def build():
    pdf = SpeakerPDF()
    pdf.set_auto_page_break(auto=True, margin=20)

    S = [
        ("COVER", "COVER - DevOps vs DevSecOps", "1:00", [
            ("say", "Chao mung moi nguoi. Hom nay chung ta se noi ve DevOps va DevSecOps - khong phai de so sanh cai nao hon cai nao, ma de hieu vi sao chung bo tro cho nhau."),
            ("say", "Bai workshop phu hop cho Developers, DevOps engineers, va ca Manager dang tim cach ap dung DevSecOps. Gom 5 chuong, 29 slides, 30 phut."),
            ("key", "DevOps cho toc do. DevSecOps cho quyen duoc di nhanh. Ca hai bo tro, khong danh doi."),
            ("tip", "De khang gia tu gioi thieu. Dam bao mic on, chieu slide ro."),
        ]),
        ("02", "OPENING HOOK - Cau chuyen Log4Shell", "1:30", [
            ("say", "Hay tuong tuong: 9:47 PM, toi thu Sau, thang 12 nam 2021. Mot developer commit dong code cuoi cung, nhan push, roi dong laptop ve an com. Pipeline xanh, tests xanh, deploy thanh cong. Moi thu hoan hao - theo dinh nghia cua DevOps."),
            ("say", "Hai tuan sau, CVE-2021-44228 duoc cong bo. Log4Shell. Doan code hoan hao do vua mo mot canh cua cho ca hanh tinh di vao."),
            ("key", "Pipeline xanh != Code an toan. CI/CD giup deploy nhanh = Lo hong cung den nhanh."),
            ("tip", "Va day la ly do hom nay chung ta o day. Cung vao chuong mot: DevOps - cuoc cach mang nua dau."),
        ]),
        ("03", "AGENDA - Loi hua & Lo trinh", "1:00", [
            ("say", "Sau hom nay, cac ban se co 3 thu: 1) Buc tranh tinh than ve DevOps va DevSecOps. 2) Khung tham chieu tu danh gia team. 3) Lo trinh 12 thang de bat dau ngay thu Hai tuan sau."),
            ("say", "Chung ta di qua 5 chuong: I-Toc do, II-Khoang trong, III-Hop dong moi, IV-Thuc chien, V-Hanh trinh."),
            ("tip", "Dung 15 giay de khang gia doc slide."),
        ]),
        ("04", "CH.I - CALMS Framework", "1:30", [
            ("say", "DevOps khong chi la Jenkins va Docker. CALMS (2010): Culture, Automation, Lean, Measurement, Sharing. 5 tru cot tao nen DevOps thuc thu."),
            ("say", "Culture: shared ownership. Automation: tu dong hoa. Lean: loai bo lang phi. Measurement: DORA. Sharing: chia se kien thuc."),
            ("key", "5 tru cot CALMS. Tools khong tao ra DevOps - chung ho tro DevOps co san trong van hoa."),
            ("tip", "DevOps co 8 giai doan. Khong co cai nao danh cho bao mat."),
        ]),
        ("05", "CH.I - DevOps Lifecycle 8 giai doan", "1:00", [
            ("say", "Vong lap DevOps: Plan > Code > Build > Test > Release > Deploy > Operate > Monitor > Plan. Nua dau Dev-centric, nua sau Ops-centric."),
            ("say", "Truoc DevOps moi nua thuoc mot team khac. DevOps bien thanh dong chay lien tuc - nhung chua co cho cho security."),
            ("key", "DevOps la vong lap 8 buoc. Khong co buoc nao danh cho security."),
        ]),
        ("06", "CH.I - DORA State of DevOps 2024", "1:30", [
            ("say", "Google DORA: Deployment frequency - Elite 127x Low. Failure rate - Elite it hon 5 lan. Lead time - Elite duoi 1 ngay. MTTR - Elite duoi 1 gio."),
            ("say", "Duoc lap lai nhieu nam: team DevOps tot deploy nhanh hon, it loi hon. Toc do va chat luong khong danh doi."),
            ("key", "Elite deploy 127x nhieu hon, that bai 5x it hon. Toc do va chat luong KHONG danh doi."),
            ("tip", "Vay DevOps co van de gi? Chuyen chuong hai: Khoang trong."),
        ]),
        ("07", "CH.II DIVIDER - Khoang trong (The Gap)", "0:30", [
            ("say", "Chuong Hai: Khoang trong. DevOps cho toc do. Nhung toc do khong mien phi. Day la cai gia nhieu cong ty da tra."),
        ]),
        ("08", "CH.II - Security Gap", "1:30", [
            ("say", "Trong DevOps goc, bao mat o cuoi line. Khi toc do deploy tang, Sec team thanh co chai."),
            ("say", "Ba van de: 1) Pen-test 2 tuan trong luc deploy 100 lan. 2) Sec team bi xem la ke thu. 3) Supply chain vo hinh - 80% code la dependency."),
            ("key", "DevOps giai Dev vs Ops. KHONG giai duoc Sec vs phan con lai."),
        ]),
        ("09", "CH.II - Business Case", "1:30", [
            ("say", "4 con so: 1) Chi phi 1 vu breach: $4.88M (IBM 2024). 2) Fix o prod dat 30-100x IDE. 3) 66% khach bo di (PwC). 4) Dau tu DevSecOps: $80-150k cho 30 dev = chua bang 3% 1 vu breach."),
            ("key", "Chi phi phong ngua < 3% chi phi 1 vu breach. Day la don bay canh tranh."),
        ]),
        ("10", "CH.II - 3 Case Studies", "2:00", [
            ("say", "Ba dem thay doi nganh:"),
            ("say", "1) SolarWinds (12/2020): Backdoor vao pipeline build. 18.000 to chuc nhan ban cap nhat chua backdoor."),
            ("say", "2) Log4Shell (12/2021): CVE-2021-44228, CVSS 10.0. Thu vien logging - RCE chi voi 1 dong log. Hang tram trieu he thong bi lo."),
            ("say", "3) Codecov (04/2021): 1 dong script bash CI bi sua. 2 thang khong phat hien. 29.000 khach hang anh huong."),
            ("key", "Ca 3 vu: dependency, build pipeline, CI script - DevOps truyen thong KHONG check."),
        ]),
        ("11", "CH.II - Cost Curve", "1:00", [
            ("say", "Uoc luong: Design=1x, Code~6x, Testing~15x, Release~30x, Production~100x. Xu huong cap so mu. Phat hien som tiet kiem 1 bac."),
            ("key", "Fix som = tiet kiem. Shift-left co ROI thuyet phuc CFO."),
            ("tip", "Chuong ba: Hop dong moi."),
        ]),
        ("12", "CH.III DIVIDER - Hop dong moi", "0:30", [
            ("say", "Chuong Ba: Hop dong moi. DevSecOps khong phai DevOps+them team. No tai dinh nghia ai chiu trach nhiem, va khi nao."),
        ]),
        ("13", "CH.III - DevSecOps Dinh nghia & 4 tru cot", "2:00", [
            ("say", "DevSecOps = bao mat la trach nhiem chung o moi giai doan. Developer hoc bao mat, Sec team lam enabler."),
            ("say", "4 tru cot: 1) Shift Left - check ngay khi go code. 2) Security as Code - chinh sach = code. 3) Automate Everything - SAST, SCA, DAST tu dong. 4) Shared Responsibility - ca team dan dat boi dev."),
            ("key", "Bao mat khong phai mot buoc - ma la thuoc tinh cua TOAN BO pipeline."),
        ]),
        ("14", "CH.III - Augmented Pipeline", "1:30", [
            ("say", "Moi giai doan co diem chen bao mat: Plan>Threat Model. Code>SAST. Build>SCA+SBOM. Test>DAST/IAST. Release>Sign. Deploy>IaC+Policy. Operate>Runtime. Monitor>SIEM."),
            ("say", "Proactive: Threat Modeling. Reactive: SIEM+Runtime. Proactive tim lo hong truoc. Reactive bat khi co chuyen."),
            ("key", "Moi giai doan DevOps can it nhat 1 bien phap bao mat."),
        ]),
        ("15", "CH.III - So sanh DevOps vs DevSecOps", "1:30", [
            ("say", "9 tieu chi: Ai chiu trach nhiem security? DevOps: Sec team rieng. DevSecOps: ca team, Sec la enabler. Khi nao check? DevOps: sau release. DevSecOps: shift left."),
            ("say", "Speed vs Security: DevOps danh doi. DevSecOps: ngan han cham, sau 3-6 thang ca hai cung tang."),
            ("key", "DevSecOps KHONG thay the DevOps - no ke thua va mo rong. Ban chi them vao."),
            ("tip", "Chuong IV: Thuc chien."),
        ]),
        ("16", "CH.IV DIVIDER - Thuc chien", "0:20", [
            ("say", "Chuong Bon: Thuc chien. Cong cu, pipeline that, KPI, roadmap 12 thang."),
        ]),
        ("17", "CH.IV - 5 loai quet + SBOM", "1:30", [
            ("say", "SAST: quet source (Semgrep). DAST: quet app dang chay (ZAP). IAST: quet co agent. SCA: quet dependency (Snyk, Trivy). IaC Scan: quet Terraform, K8s (Checkov)."),
            ("say", "SBOM: Bill of Materials. Co Log4Shell -> search 5 phut. CycloneDX. Syft."),
            ("key", "SCA + SBOM la quan trong nhat. 80% codebase la dependency."),
        ]),
        ("18", "CH.IV - Pipeline mau 7 gate", "2:00", [
            ("say", "7 gate: 1) Gitleaks. 2) Semgrep SAST. 3) Trivy SCA. 4) Checkov+Conftest IaC. 5) Trivy+Syft+Cosign. 6) ArgoCD+Flagger canary. 7) Falco runtime."),
            ("say", "Scan < 5 phut. Neu PR cho 30 phut, dev se tat. YAML chi 10%. 90% la triage, training, process."),
            ("key", "Scan < 5 phut. Fail fast. YAML chi 10%."),
        ]),
        ("19", "CH.IV - 5 Companion Concepts", "1:00", [
            ("say", "He sinh thai: GitOps (ArgoCD), Observability (OpenTelemetry), Progressive Delivery (Flagger), Secret Management (Vault), SLO+Error Budget."),
            ("key", "Biet ten + dung tool = du de bat dau."),
        ]),
        ("20", "CH.IV - Policy-as-Code", "1:30", [
            ("say", "Nhu canh sat giao thong: viet luat, gan camera, phat tu dong. Do la Policy-as-Code."),
            ("say", "Policy = luat. Admission Controller = camera phat nguoi. Policy Engine = canh sat (GateKeeper, Kyverno)."),
            ("key", "PaC bien PDF 50 trang thanh code - duoc test, version, tu dong thuc thi."),
        ]),
        ("21", "CH.IV - GateKeeper vs Kyverno", "1:30", [
            ("say", "GateKeeper: OPA+Rego, linh hoat, dung ngoai K8s. Kyverno: YAML thuan, 200+ policy mau, bat dau nhanh."),
            ("say", "Team backend -> GateKeeper. Team K8s -> Kyverno. Khong biet -> Kyverno."),
            ("key", "Bat dau bang Kyverno. Sau 6 thang them GateKeeper cho use case dac thu."),
        ]),
        ("22", "CH.IV - Speed vs Security", "1:30", [
            ("say", "That tha: Thang 0-3 cham 10-20%. Thang 3-6 hoa von. Thang 6-12 nhanh hon (it rollback, it hotfix, it audit)."),
            ("say", "DORA 2024: team co security tich hop sau co throughput cao hon."),
            ("key", "3 thang dau cham 15%. Sau 6 thang nhanh hon 30%. Cam ket trung thuc."),
        ]),
        ("23", "CH.IV - Compliance", "1:30", [
            ("say", "1) ND 13/2023 - bao ve du lieu ca nhan VN. DPIA, thong bao 72h. 2) PCI-DSS v4.0 - SAST/SCA dinh ky. 3) ISO 27001:2022 - Annex A.14 secure SDLC."),
            ("key", "DevSecOps TU SINH evidence cho ca 3. Compliance = byproduct."),
        ]),
        ("24", "CH.IV - KPI Dashboard (6 chi so)", "1:30", [
            ("say", "Security: MTTR vuln < 7 ngay. Gate > 90%. MTTD < 1 gio. Escape rate < 5%. Speed: Deploy frequency hang ngay+. Lead time < 1 ngay."),
            ("key", "Neu security keo cham toc do - ban lam sai. Ca 6 phai cung tang."),
        ]),
        ("25", "CH.IV - Maturity Model (5 Level)", "1:00", [
            ("say", "L1 Ad-hoc. L2 Reactive. L3 Integrated (SAST+SCA+block). L4 Continuous (+DAST+IaC+SBOM). L5 Self-Healing (auto-fix)."),
            ("say", "3 cau hoi: Pipeline block CVE HIGH khong? Bao lau chua threat modeling? Biet container version log4j khong?"),
            ("key", "Hon cac cong ty dang L1-L2. OK - quan trong biet huong di."),
        ]),
        ("26", "CH.V - 5 Anti-patterns", "1:30", [
            ("say", "1) Mua tool thay vi doi process (Tool=20%). 2) Khong training (can 40h/nguoi/nam). 3) Sec team siloed. 4) Khong executive sponsor. 5) Bo qua DX."),
            ("key", "Ca 5 deu chung: coi DevSecOps la du an MUA TOOL, khong phai doi VAN HOA."),
        ]),
        ("27", "CH.V - Roadmap 12 thang (4 pha)", "2:00", [
            ("say", "P1 (0-3m, ~$5k): SCA, secret scan, training, baseline. P2 (3-6m): SAST, threat model, Champion. P3 (6-12m, ~$80-150k): DAST, IaC, PaC, SBOM. P4 (12m+): Runtime, Chaos, Bug bounty, Compliance."),
            ("key", "3 thang dau chi co mot muc tieu: NHIN THAY. Khong the bao ve thu khong do."),
        ]),
        ("28", "EPILOGUE - Big Idea / Summary", "1:30", [
            ("say", "Neu DevOps cho toc do, DevSecOps cho quyen duoc di nhanh. $4.88M moi vu breach, 66% khach bo di."),
            ("say", "Action tuan nay: 1) SCA+secret scan. 2) Executive sponsor. 3) KPI: DORA + MTTR vuln."),
            ("key", "DevOps = toc do. DevSecOps = quyen duoc di nhanh."),
        ]),
        ("29", "Q&A - Cam on", "0:30", [
            ("say", "Mo Q&A. Nhan Home ve dau, F de fullscreen."),
            ("note", "Chuan bi 3-4 cau hoi phong van. VD: Team ban Level may? Ai tung gap scan lau bi dev tat?"),
            ("note", "Neu hoi chi phi: $80-150k < 3% 1 vu breach."),
        ]),
    ]

    # Cover
    pdf.add_page()
    pdf.ln(40)
    pdf.set_font(pdf.used, "B", 28)
    pdf.set_text_color(20, 60, 120)
    pdf.cell(0, 14, "DEVOPS vs DEVSECOPS", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font(pdf.used, "", 14)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 8, "Workshop: A Practitioner's Guide", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(8)
    pdf.set_draw_color(20, 60, 120)
    pdf.line(60, pdf.get_y(), 150, pdf.get_y())
    pdf.ln(8)
    pdf.set_font(pdf.used, "B", 16)
    pdf.set_text_color(40, 40, 40)
    pdf.cell(0, 8, "SPEAKER SCRIPT", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)
    pdf.set_font(pdf.used, "", 10)
    pdf.set_text_color(100, 100, 100)
    for d in ["29 slides  |  5 chuong", "25-30 phut  |  Intermediate", "Tai lieu danh cho SPEAKER"]:
        pdf.cell(0, 6, d, align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(20)
    pdf.set_font(pdf.used, "", 8)
    pdf.set_text_color(140, 140, 140)
    pdf.cell(0, 5, "Generated: 2026-05-18", align="C", new_x="LMARGIN", new_y="NEXT")

    # TOC
    pdf.add_page()
    pdf.set_font(pdf.used, "B", 16)
    pdf.set_text_color(20, 60, 120)
    pdf.cell(0, 10, "PHAN BO THOI GIAN", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)
    for ch, title, t in [
        ("CH.I", "Toc do: CALMS, Lifecycle, DORA 2024", "4 phut"),
        ("CH.II", "Khoang trong: Security Gap, Business Case, Case Studies, Cost Curve", "5 phut"),
        ("CH.III", "Hop dong moi: Dinh nghia, Pipeline, So sanh", "4 phut"),
        ("CH.IV", "Thuc chien: Scan, Pipeline, PaC, KPI, Maturity", "9 phut"),
        ("CH.V", "Hanh trinh: Anti-patterns, Roadmap 12 thang", "3 phut"),
    ]:
        pdf.set_font(pdf.used, "B", 9)
        pdf.cell(14, 5, ch)
        pdf.set_font(pdf.used, "", 9)
        pdf.cell(130, 5, title)
        pdf.cell(30, 5, t, align="R", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(4)
    pdf.set_font(pdf.used, "B", 9)
    pdf.set_text_color(100, 60, 20)
    pdf.cell(0, 5, "Tong: ~25-30 phut (khong tinh Q&A)", new_x="LMARGIN", new_y="NEXT")

    # Content
    for num, label, timing, points in S:
        pdf.add_page()
        pdf.section(num, label, timing, points)

    # Quick Reference
    pdf.add_page()
    pdf.set_font(pdf.used, "B", 14)
    pdf.set_text_color(20, 60, 120)
    pdf.cell(0, 8, "QUICK REFERENCE", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    refs = [
        ("KEY DATA", [
            ("Chi phi 1 vu breach", "$4.88M (IBM 2024)"),
            ("Khach hang bo di", "66% (PwC)"),
            ("Elite deploy gap", "127x Low (DORA 2024)"),
            ("Fix o prod vs IDE", "30-100x"),
        ]),
        ("TOP TOOLS", [
            ("SCA", "Trivy / Snyk / Dependabot"),
            ("SAST", "Semgrep / CodeQL"),
            ("SBOM", "Syft / CycloneDX"),
        ]),
        ("COMPLIANCE", [
            ("VN", "Nghi dinh 13/2023/ND-CP"),
            ("Payment", "PCI-DSS v4.0"),
            ("Enterprise", "ISO 27001:2022"),
        ]),
        ("ROADMAP", [
            ("P1 (0-3m)", "SCA + Secret scan + Training"),
            ("P2 (3-6m)", "SAST + Threat model + Champion"),
            ("P3 (6-12m)", "DAST + IaC + PaC + SBOM"),
            ("P4 (12m+)", "Runtime + Chaos + Bug bounty"),
        ]),
    ]
    for sec_title, items in refs:
        pdf.set_font(pdf.used, "B", 10)
        pdf.set_text_color(40, 40, 80)
        pdf.cell(0, 6, sec_title, new_x="LMARGIN", new_y="NEXT")
        for label, value in items:
            pdf.set_font(pdf.used, "B", 8)
            pdf.set_text_color(60, 60, 60)
            w = pdf.get_string_width(label) + 2
            pdf.cell(w, 5, label)
            pdf.set_font(pdf.used, "", 8)
            pdf.set_text_color(100, 100, 100)
            pdf.cell(0, 5, value, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(3)

    out = "/Users/vinh/Desktop/NA/workshop/devops-vs-devsecops-speaker-script.pdf"
    pdf.output(out)
    print("OK:", out)
    print("Pages:", pdf.page_no())

if __name__ == "__main__":
    build()
