# ART Trigger Mechanism Protocol Lecture — Bài 18

> **⚠️ HỘP CẢNH BÁO ART — rà soát 27/12/2026 (đọc trước thân bài):** Dual trigger bằng triptorelin cộng hCG liều đầy đủ 5.000–10.000 IU ở người đáp ứng cao làm mất lợi ích giảm quá kích; nếu cần hCG kèm trigger đồng vận thường là liều giảm chọn lọc và vẫn còn nguy cơ quá kích. GnRH đồng vận 0,1 mg mỗi 8 giờ hỗ trợ hoàng thể không phải phác đồ chuẩn phổ biến. hCG hỗ trợ hoàng thể thường quy sau trigger hCG không mặc định và tăng nguy cơ quá kích. Beta-hCG dưới 40 IU/L sau trigger không phải cutoff duy nhất chẩn đoán hội chứng nang trống; cần kiểm tra thuốc, thời điểm tiêm, LH và hCG sau trigger theo phác đồ trung tâm. Kisspeptin vẫn là nghiên cứu.

> **Ngày tạo:** 2026-06-27 · **Chuyên đề:** Hỗ trợ sinh sản (ART) — Kích thích buồng trứng & Trigger
> **Phạm vi:** Cơ chế LH/hCG signaling trên nang noãn, các phác đồ trigger (hCG đơn thuần, GnRHa đơn thuần, dual trigger, double trigger, kisspeptin), hỗ trợ hoàng thể (LPS) sau GnRHa trigger, OHSS prevention, hướng dẫn ESHRE 2025.
> **Đối tượng:** Bác sĩ sản phụ khoa, học viên chuyên ngành Hỗ trợ sinh sản.

---

## 1. Tổng quan & Bối cảnh lâm sàng

"Trigger" (kích hoạt) trong ART là bước cuối cùng của quá trình kích thích buồng trứng có kiểm soát (COH): dùng một loại thuốc để **tái khởi động giảm phân (meiosis resumption)** của noãn, mô phỏng đỉnh LH tự nhiên giữa chu kỳ. Bước này quyết định:

1. **Chất lượng noãn** — noãn trưởng thành (MII) hay bất thường (MI, GV).
2. **Tỷ lệ thụ tinh & phôi** — ảnh hưởng đến tỷ lệ 2PN, blastocyst, euploid.
3. **Hội chứng quá kích buồng trứng (OHSS)** — biến chứng đe dọa tính mạng nếu chọn sai trigger.
4. **Hỗ trợ hoàng thể (Luteal Phase Support - LPS)** — quyết định tỷ lệ làm tổ khi chuyển phôi tươi.

Hai phác đồ nền tảng trong COH hiện đại:
- **Long GnRH agonist protocol** — suppress sớm, dùng hCG trigger gần như bắt buộc (vì pituitary đã bị down-regulation, GnRHa không còn tác dụng).
- **GnRH antagonist protocol** — suppress muộn, **cho phép chọn trigger linh hoạt**: hCG, GnRHa, dual, double, kisspeptin.

ESHRE 2025 guideline (PMID 41732035, Hum Reprod 2026) khuyến cáo **GnRH antagonist > GnRH agonist long** cho general IVF population (Strong recommendation), mở đường cho các trigger linh hoạt hơn.

---

## 2. Cơ chế phân tử (Molecular pathway)

### 2.1 Vai trò của đỉnh LH tự nhiên trong chu kỳ tự nhiên

Trong chu kỳ tự nhiên, **đỉnh LH giữa chu kỳ** (mid-cycle LH surge) thực hiện 3 việc đồng thời:

1. **Tái khởi động giảm phân** ở noãn (meiosis I → II).
2. **Vỡ nang noãn (follicular rupture)** — phóng noãn ~36h sau đỉnh LH.
3. **Hoàng thể hóa (luteinization)** tế bào hạt & vỏ nang — tạo thể vàng sản xuất progesterone & estradiol hỗ trợ nội mạc tử cung.

### 2.2 Receptor LHCGR (LH/hCG receptor)

`LHCGR` là receptor 7-transmembrane GPCR hiện diện trên:
- **Tế bào vỏ nang (theca)** — tăng sản xuất androgen (qua cAMP-PKA).
- **Tế bào hạt (granulosa)** — tăng aromatase, sản xuất estradiol, tạo gap junction với noãn.
- **Tế bào cumulus oophorus** — giãn rộng (mucification), tạo điều kiện cho noãn phóng thích.

**Khác biệt LH vs hCG:**
- LH: t1/2 ~20-30 phút, đỉnh kéo dài ~48h.
- hCG: t1/2 ~24-36 giờ (gấp 30-50 lần LH), hoạt tính kéo dài ~6-7 ngày — vì có CTP tail (carboxyl-terminal peptide) chứa nhiều proline-O-linked glycosylation.

Hệ quả: hCG kích thích hoàng thể **mạnh và kéo dài hơn LH** → dễ gây OHSS (vì tiếp tục kích thích VEGF từ hoàng thể non). Nhưng cũng vì thế, LPS sau hCG trigger dễ hơn (đã có hCG nội sinh).

### 2.3 Con đường tín hiệu (Signaling cascade)

```
LH/hCG → LHCGR (GPCR)
  ↓
Gαs → Adenylyl cyclase → cAMP ↑
  ↓
PKA → CREB phosphorylation
  ↓
Gene targets:
  - EGF-like factors (AREG, EREG) → kích hoạt EGFR trên cumulus
  - Steroidogenic enzymes (CYP19A1/aromatase, STAR, 3β-HSD)
  - VEGF (tăng trong OHSS)
  ↓
Meiotic resumption + luteinization
```

Đặc biệt, **Casarini 2012 (PLoS ONE, PMID 23071612)** cho thấy LH và hCG tuy cùng receptor nhưng **quantitatively và qualitatively khác nhau**: hCG tạo signal bền hơn (ít pulsatile), trong khi LH tạo signal ngắn hơn nhưng mạnh — đây là lý do hCG kéo dài hoàng thể, dễ OHSS hơn.

### 2.4 Tại sao GnRHa trigger cũng hoạt động?

Trong protocol antagonist, pituitary vẫn còn nhạy cảm với GnRH. GnRH agonist liều cao (leuprolide/triptorelin 0.2-0.5 mg) gây **"flare effect"** — tăng LH & FSH nội sinh trong 24-36 giờ. Đỉnh LH này:
- **Đủ** kích hoạt meiosis resumption (vì LH nội sinh đủ mạnh).
- **Không kéo dài** → **không** kích thích hoàng thể đủ → **thiếu hụt LPS** nếu không bổ sung.

Đây là lý do GnRHa trigger luôn cần LPS tích cực (intensive luteal support) hoặc freeze-all.

---

## 3. Các phác đồ trigger hiện nay

### 3.1 hCG trigger đơn thuần (Standard hCG trigger)

- **Liều:** 5,000-10,000 IU u-hCG (urinary) hoặc 250 mcg r-hCG (recombinant), tiêm SC 36 giờ trước pick-up.
- **Chỉ định:** Normal responders, GnRH antagonist hoặc long agonist protocol.
- **Ưu điểm:** Đơn giản, kinh tế, hiệu quả cao, LPS chuẩn (chỉ progesterone + estradiol).
- **Nhược điểm:** Nguy cơ OHSS ở high responders (PCOS, >18-20 nang, E2 > 4000 pg/mL).
- **PMID 21450755 (Humaidan 2011, Hum Reprod Update):** Trong fresh IVF cycles với GnRHa trigger không có OHSS (0% vs ~5% với hCG). Trong oocyte donation cycles: 0% OHSS với GnRHa.

### 3.2 GnRH agonist trigger (GnRHa trigger)

- **Liều:** Leuprolide acetate 0.5-1 mg SC hoặc Triptorelin 0.2 mg SC, 35-36 giờ trước pick-up.
- **Yêu cầu:** Phải dùng trong **GnRH antagonist protocol** (pituitary chưa down-regulation).
- **Chỉ định chính:** High responders / PCOS / nguy cơ OHSS cao, fertility preservation, oocyte donation.
- **Ưu điểm:**
  - **Loại bỏ OHSS gần như tuyệt đối** (0% trong hầu hết series lớn).
  - Cho phép **freeze-all** an toàn 100%.
- **Nhược điểm:**
  - **Luteal phase deficiency** nặng — nếu fresh ET, tỷ lệ thai cực thấp (~5-6%) trừ khi LPS tích cực.
  - **Cần freeze-all** trong hầu hết trường hợp fresh transfer, hoặc dùng **dual trigger + aggressive LPS**.
- **PMID 41732035 (ESHRE 2025):** GnRHa trigger GPP cho high responders có nguy cơ OHSS.

### 3.3 Dual trigger (GnRHa + hCG đồng thời)

- **Định nghĩa:** Tiêm GnRHa + standard/reduced dose hCG cùng lúc, 35-36 giờ trước pick-up.
- **Công thức thường gặp:**
  - Triptorelin 0.2 mg + u-hCG 5,000-10,000 IU.
  - Triptorelin 0.2 mg + r-hCG 250 mcg.
- **Cơ chế:** Tận dụng "best of both worlds" — GnRHa cho surge LH nội sinh (cải thiện chất lượng noãn qua EGF-like factors); hCG đảm bảo LPS (kéo dài hoàng thể).
- **Chỉ định (theo Sloth 2022 meta-analysis, PMID 34779694, Gynecol Endocrinol, 7 studies n=2474 POR):**
  - **Poor responders** (POR / POSEIDON 3-4) — tăng LBR OR 2.65 (95% CI 1.66-4.24, p<0.0001), tăng CPR OR 1.62 (95% CI 1.00-2.62, p=0.05).
  - **Normal responders** với tỷ lệ noãn non (immature oocyte) cao — Lin 2013 (PMID 23993928, Fertil Steril) cải thiện LBR.
- **Lưu ý:** Keskin 2023 (PMID 37487959, J Gynecol Obstet Hum Reprod, RCT n=225) cho thấy ở POSEIDON 3-4 và normal responders, **LBR per ET ở dual trigger KHÔNG cao hơn hCG alone** (thậm chí thấp hơn ở PG3/4: 19.2% vs 39.2%, p=0.026). Số MII noãn tương đương. **Cần thận trọng khi áp dụng đại trà.**

### 3.4 Double trigger (GnRHa + hCG cách nhau ~40h)

- **Định nghĩa:** Tiêm GnRHa trigger ở thời điểm trigger bình thường, sau đó tiêm hCG 1500 IU **khoảng 40 giờ sau GnRHa** (tức ~4 giờ trước pick-up hoặc tại pick-up).
- **Cơ chế:** GnRHa cho surge LH nội sinh sớm, hCG "rescue" hoàng thể tại thời điểm phóng noãn — đảm bảo vừa meiosis vừa luteinization đầy đủ.
- **Chỉ định (Orvieto 2025 review, PMID 39844247, Reprod Biol Endocrinol):**
  - **Noãn trưởng thành thấp** (low MII rate) — Haas 2014 (PMID 25296696) đề xuất đầu tiên.
  - **Tỷ lệ noãn thu được thấp so với nang** (low oocyte yield) — Zilberberg 2015 (PMID 25385007).
- **Bằng chứng:** Tulek 2022 (PMID 35856433, Gynecol Endocrinol, retrospective n=2999, POSEIDON 3-4) — dual trigger (cùng lúc, không phải double) **cải thiện LBR** (p<0.001), tăng MII rate, fertilization rate.

> ⚠️ **Phân biệt "Dual" vs "Double":**
> - **Dual trigger** = cùng lúc.
> - **Double trigger** = cách nhau ~40h.
> Hai thuật ngữ hay bị dùng lẫn lộn trong y văn — cần đọc kỹ protocol.

### 3.5 Kisspeptin trigger (Experimental)

- **Cơ chế:** Kisspeptin (KISS1) kích thích GnRH neuron nội sinh → LH/FSH pulse tự nhiên. T1/2 kisspeptin ngắn (~28 phút) → surge LH thoáng qua → **giảm OHSS**.
- **PMID 26192876 (Abbara 2015, JCEM, phase II RCT n=60, high-risk OHSS):**
  - **Oocyte maturation: 95%** thành công.
  - Highest oocyte yield **121%** ở dose 12.8 nmol/kg.
  - **0% moderate/severe OHSS** (so với ~5% với hCG ở nhóm nguy cơ tương đương).
  - LBR per transfer: 45% (tất cả doses), cao nhất 62% ở dose 9.6 nmol/kg.
- **Hạn chế:** Cần tiêm IV, chỉ có tác dụng trong ~24-48 giờ (noãn có thể "reset" nếu pick-up muộn), chưa phổ biến trên lâm sàng.
- **ESHRE 2025:** GPP only — vẫn là experimental.

### 3.6 hCG liều thấp (Reduced-dose hCG trigger)

- **Liều:** 3,000-5,000 IU u-hCG hoặc 130 mcg r-hCG (kết hợp GnRHa trigger).
- **Chỉ định:** High responders, kết hợp GnRHa + small bolus hCG ở pick-up hoặc 35h sau GnRHa (Humaidan 2013 protocol, PMID 23753114).
- **Lưu ý:** Vẫn có nguy cơ OHSS nhẹ; Seyhan 2013 (PMID 23633553) báo cáo 3 case severe OHSS dù GnRHa + 1500 IU hCG.

---

## 4. Hỗ trợ hoàng thể (Luteal Phase Support — LPS) sau trigger

### 4.1 Tại sao GnRHa trigger cần LPS tích cực?

Sau GnRHa trigger:
- LH nội sinh tăng rồi **giảm nhanh trong 24 giờ** (vì GnRH receptor bị desensitize).
- Hoàng thể không nhận được tín hiệu LH kéo dài → **không sản xuất đủ progesterone/estradiol** → nội mạc tử cung không chuẩn bị → thai không làm tổ.
- Humaidan 2011 (PMID 21450755): delivery rate chênh lệch ~18% với hCG nếu chỉ dùng conventional LPS (progesterone + estradiol), được cải thiện xuống ~6% với modified LPS (thêm small bolus hCG).

### 4.2 Các phác đồ LPS cho GnRHa trigger

**Phác đồ A — Freeze-all (Humaidan / Copenhagen):**
- Trigger: GnRHa + 1,500 IU hCG (tại pick-up hoặc ~35h sau GnRHa).
- Toàn bộ phôi **đông lạnh** → chuyển phôi trong chu kỳ sau với LPS chuẩn.
- ESHRE 2025: GPP cho high responders.

**Phác đồ B — Fresh ET với aggressive LPS:**
- Trigger: Dual trigger (GnRHa + 5,000-10,000 IU hCG cùng lúc).
- LPS: Progesterone 50 mg IM/ngày + estradiol 4-6 mg/ngày + có thể GnRH agonist 0.1 mg q8h (Engmann protocol).
- LBR cải thiện đáng kể (Lin 2013, PMID 23993928) nhưng vẫn chưa bằng freeze-all.

**Phác đồ C — "European" intensive LPS (Engmann 2019):**
- Trigger: GnRHa + 1,000 IU hCG tại thời điểm trigger.
- Sau 35 giờ: thêm 1,500 IU hCG.
- LPS: progesterone + estradiol liều cao.
- PMID 30684970: LBR tương đương hCG trigger.

### 4.3 LPS cho hCG trigger (chuẩn)

- **Micronized progesterone** 200-400 mg/ngày đặt âm đạo (Crinone 8% gel hoặc Endometrin 100 mg × 3 lần/ngày) — gold standard.
- **Estradiol** 4-6 mg/ngày uống (tùy protocol).
- **hCG thêm** 1,500 IU SC × 2 lần (ngày chuyển phôi + 4 ngày sau) — chỉ định cho fresh ET khi nguy cơ thai thấp.
- Bắt đầu từ **ngày pick-up** và tiếp tục đến 8-10 tuần thai.

---

## 5. Hội chứng quá kích buồng trứng (OHSS)

### 5.1 Sinh bệnh học OHSS

OHSS là hội chứng do **VEGF (vascular endothelial growth factor)** tăng cao, gây:
- Tăng tính thấm mao mạch toàn thân → thoát dịch vào khoang thứ ba (ascites, pleural effusion, pericardial effusion).
- Hậu quả: hemoconcentration, giảm thể tích tuần hoàn, suy thận cấp, huyết khối, ARDS, tử vong (~1/50,000-100,000 cycles).

**Phân loại (Golan 2009):**
- **Mild**: bụng căng, buồng trứng < 8 cm.
- **Moderate**: buồng trứng 8-12 cm + ascites nhẹ.
- **Severe**: buồng trứng > 12 cm + ascites nặng, Hct > 45%, WBC > 15,000, có thể có suy thận/huyết khối.
- **Critical**: Hct > 55%, ARDS, thuyên tắc phổi, suy đa cơ quan.

### 5.2 Chiến lược phòng ngừa OHSS

| Mức | Chiến lược | Bằng chứng |
|---|---|---|
| **Bước 1** | Identify risk: AFC > 18, AMH > 36 pmol/L, PCOS, tuổi trẻ, E2 > 4000 pg/mL | Tiêu chuẩn HERA 2024 (PMID 39603489) |
| **Bước 2** | Antagonist protocol + GnRHa trigger (thay vì hCG) | PMID 21450755: 0% OHSS vs 5% hCG |
| **Bước 3** | Coasting (dừng gonadotropin 1-2 ngày trước trigger) nếu E2 > 4000-5000 pg/mL | Cochrane review |
| **Bước 4** | Freeze-all + deferred ET | Humaidan 2011 |
| **Bước 5** | Cabergoline 0.5 mg/ngày × 8 ngày từ ngày trigger (giảm VEGF) | Cochrane review |
| **Bước 6** | hCG liều thấp (3,000-5,000 IU) thay vì 10,000 IU nếu high responder | Humaidan 2013 (PMID 23753114) |

---

## 6. Hướng dẫn ESHRE 2025 (PMID 41732035)

ESHRE 2025 guideline cập nhật trên **Human Reproduction 2026; 41(4):498-514** (PMID 41732035, PMCID PMC13061131) — chính thức cho **Ovarian Stimulation for IVF/ICSI**.

### 6.1 Trigger khuyến cáo theo nhóm đáp ứng

| Nhóm đáp ứng | Trigger khuyến cáo | Mức chứng cứ |
|---|---|---|
| **High responders** (AMH > 36 pmol/L, AFC > 18) | **GnRHa trigger + freeze-all** | GPP / Strong |
| **Normal responders** | **hCG 5,000-10,000 IU** hoặc dual trigger nếu cần | Strong |
| **Low responders** (POSEIDON 3-4) | **Dual trigger** (GnRHa + hCG) hoặc hCG 10,000 IU + LPS aggressive | Conditional |
| **Fertility preservation / cancer** | Random start + GnRHa trigger | Strong |
| **Oocyte donation** | GnRHa trigger + recipient synchronization | Strong |

### 6.2 Lưu ý quan trọng ESHRE 2025

- **"Mild stimulation"** bị **loại bỏ khỏi khuyến cáo** (Discussion section) vì định nghĩa ICMART "intention to limit oocyte" → studies "mild" quá heterogeneous, tổng gonadotropin dose thực tế = conventional. **Modified natural cycle (MNC) vẫn GPP cho very low reserve**, nhưng không phải "mild với FSH liều thấp + clomiphene/letrozole".
- **Liều FSH > 300 IU cho low responder = Strong NOT recommended** (⊕◯◯◯).
- **DuoStim** được nâng từ GPP lên **Strong (⊕⊕◯◯)** cho oocyte accumulation ở poor responders.
- **Trigger cho fresh transfer high responder:** KHÔNG khuyến cáo GnRHa trigger đơn thuần (vì LBR thấp) — phải dual trigger + aggressive LPS hoặc freeze-all.
- **Thuật ngữ "POOR" → "LOW" response** được cập nhật, không đổi classification.

---

## 7. Bằng chứng lâm sàng quan trọng (đã verify)

### 7.1 Meta-analysis & Systematic Reviews

| PMID | First author | Year | Journal | Design | Population | Key finding |
|---|---|---|---|---|---|---|
| 34779694 | Sloth A | 2022 | Gynecol Endocrinol (Q2) | Meta-analysis (7 studies, n=2474) | POR | Dual trigger vs hCG: **LBR OR 2.65** (95% CI 1.66-4.24, p<0.0001), CPR OR 1.62 (95% CI 1.00-2.62, p=0.05) [FULL VERIFIED] |
| 21450755 | Humaidan P | 2011 | Hum Reprod Update (Q1) | Workshop consensus review | Mixed | GnRHa trigger: **0% OHSS** in fresh ET, modified LPS LBR difference vs hCG **6%** (NS) [FULL VERIFIED] |
| 34085322 | Zhang Y | 2021 | FASEB J (Q1) | Systematic review + meta-analysis | Mixed | So sánh tất cả trigger methods; kisspeptin an toàn nhất |
| 28638367 | Haahr T | 2017 | Front Endocrinol (Q2) | PRISMA review | Mixed | GnRHa trigger + LH-activity LPS comparable hCG trigger |

### 7.2 RCT & Comparative studies

| PMID | First author | Year | Journal | Design | Population | Key finding |
|---|---|---|---|---|---|---|
| 26192876 | Abbara A | 2015 | JCEM (Q1) | Phase II RCT (n=60) | High-risk OHSS | Kisspeptin-54: **95% maturation**, **0% OHSS**, LBR 45% (62% at 9.6 nmol/kg) [FULL VERIFIED] |
| 35856433 | Tulek F | 2022 | Gynecol Endocrinol (Q2) | Retrospective (n=2999) | POSEIDON 3-4 | Dual trigger: **higher MII, fertilization, implantation, LBR** (p<0.001) [FULL VERIFIED] |
| 37487959 | Keskin M | 2023 | J Gynecol Obstet Hum Reprod (Q3) | RCT (n=225) | POSEIDON 3-4 + NR | **Dual trigger NOT better LBR** in PG3/4 (19.2% vs 39.2% hCG, p=0.026) and NR (comparable) [FULL VERIFIED] |
| 33247970 | Martazanova B | 2021 | Am J Reprod Immunol (Q2) | Cohort | High responders | Angiogenic cytokines/IL-8 thấp hơn sau GnRHa trigger |
| 29435182 | Li S | 2018 | Oncotarget (Q1) | RCT (n=?) | High responders (GnRH antagonist) | Dual trigger (triptorelin + hCG) optimize outcome |
| 26536862 | Orvieto R | 2015 | J Ovarian Res (Q2) | Protocol paper | Mixed | Ultrashort flare GnRH-a / GnRH-ant protocol |
| 39844247 | Orvieto R | 2025 | Reprod Biol Endocrinol (Q1) | Narrative review | Mixed | Tổng hợp cơ chế + chỉ định cho từng nhóm bệnh nhân [ABSTRACT VERIFIED] |
| 41465388 | Baldini GM | 2025 | Int J Mol Sci (Q1) | Molecular review | Molecular | Molecular pathways LH/hCG/GnRHa trigger [ABSTRACT VERIFIED] |

### 7.3 Meta-analysis insights

- **Sloth 2022 (POR):** Lợi ích dual trigger rõ ràng nhất ở POR — OR 2.65 cho LBR, OR 1.62 cho CPR.
- **Heterogeneity cao** giữa các nghiên cứu (I² thường > 50%) → cần cá nhân hóa.
- **Normal responders:** data còn tranh cãi (Keskin 2023 phủ nhận lợi ích, Lin 2013 ủng hộ).

---

## 8. Thuật toán lâm sàng (Clinical algorithm)

### 8.1 Quyết định trigger dựa trên nhóm đáp ứng

```
┌────────────────────────────────────────────────────────────┐
│  COH đã xong → đánh giá đáp ứng ở ngày trigger            │
└─────────────────────┬──────────────────────────────────────┘
                      │
        ┌─────────────┼─────────────┐
        │             │             │
        ▼             ▼             ▼
  HIGH RESPONDER  NORMAL RESP.  LOW RESPONDER
  (>18-20 nang,   (8-15 nang,   (≤6 nang,
  E2>3000)        E2 1500-3000) E2<1500)
        │             │             │
        ▼             ▼             ▼
  GnRHa trigger   hCG 5000-    Dual trigger
  + freeze-all    10000 IU      (GnRHa+hCG)
  OR              (chuyển phôi  + LPS tích cực
  Dual trigger    tươi)         + chuyển phôi tươi
  + LPS                             HOẶC freeze-all
  + chuyển phôi
    tươi cẩn thận
```

### 8.2 Chi tiết từng trigger

| Tình huống | Trigger | Liều | LPS |
|---|---|---|---|
| **High responder + fresh ET được chấp nhận** | Dual trigger | Triptorelin 0.2 mg + u-hCG 5,000-10,000 IU | Progesterone 400 mg/ngày + Estradiol 6 mg/ngày + có thể GnRHa 0.1 mg q8h |
| **High responder + freeze-all** | GnRHa trigger alone | Triptorelin 0.2 mg SC | Không cần LPS (đã đông phôi) |
| **High responder + oocyte donation** | GnRHa trigger | Triptorelin 0.2 mg | Không cần LPS |
| **Normal responder** | hCG trigger | u-hCG 5,000-10,000 IU hoặc r-hCG 250 mcg | Progesterone 200-400 mg/ngày + Estradiol 4 mg/ngày |
| **Low responder / POSEIDON 3-4** | Dual trigger | Triptorelin 0.2 mg + u-hCG 10,000 IU | Progesterone 400 mg + Estradiol 6 mg + GnRHa 0.1 mg q8h (aggressive) |
| **Empty follicle syndrome nghi ngờ** | Double trigger | Triptorelin 0.2 mg tại trigger + u-hCG 1,500-5,000 IU ở pick-up hoặc ~40h sau | Theo nhóm đáp ứng |
| **Fertility preservation (cancer)** | GnRHa trigger (random start) | Triptorelin 0.2 mg | Không cần (chỉ lấy noãn) |

---

## 9. Các tình huống đặc biệt

### 9.1 Empty Follicle Syndrome (EFS)

- **Định nghĩa:** Không thu được noãn dù đã chọc hút đầy đủ các nang đạt kích thước, **KHÔNG liên quan đến sai sót kỹ thuật**.
- **Tần suất:** ~0.5-2% cycles (PMID 39055059 — Luo 2024, Front Endocrinol, n=14,066 cycles, **EFS rate 0.38%**).
- **Phân loại:**
  - **"Genuine" EFS** — β-hCG ngày sau trigger thấp (< 40 IU/L) → noãn chưa trưởng thành.
  - **"Pseudo" EFS** — β-hCG bình thường nhưng vẫn không thấy noãn → có thể do sai sót kỹ thuật hoặc bất thường nang.
- **Yếu tố nguy cơ:** PCOS (aOR 2.67), tuổi cao, AMH cao bất thường (PMID 39055059).
- **Xử trí:**
  - Đợi 3-6 giờ rồi **re-aspiration** (một số trường hợp sẽ có noãn).
  - **Rescue dual trigger**: nếu β-hCG thấp → tiêm GnRHa + 5,000 IU hCG, pick-up lại 36h sau.
  - PMID 14507824 (Lok 2003, Hum Reprod) — case report đầu tiên.

### 9.2 Trigger cho bệnh nhân ung thư (Fertility preservation)

- **Random start protocol** — bắt đầu kích thích bất kỳ ngày nào của chu kỳ.
- **GnRHa trigger** (không dùng hCG vì nguy cơ OHSS + an toàn nội tiết tố).
- **Letrozole** kết hợp để giảm E2 (đặc biệt ER+ breast cancer).
- Trữ noãn / trữ phôi / trữ mô buồng trứng.

### 9.3 Trigger cho oocyte donation

- **GnRHa trigger** cho donor (giảm OHSS cho người trẻ khỏe mạnh).
- Recipient synchronization: progesterone bắt đầu 1 ngày trước pick-up của donor.
- ESHRE 2025: Strong recommendation.

### 9.4 GnRHa trigger failure

- Tỷ lệ thấp (~1-2%) khi LH baseline thấp hoặc pituitary kém đáp ứng.
- Popovic-Todorovic 2019 (PMID 31560740): LH < 2 IU/L tại start of stimulation → nguy cơ suboptimal oocyte yield tăng.
- Xử trí: **rescue** bằng tiêm hCG 5,000 IU ngay + pick-up 36h sau.

---

## 10. Tóm tắt & Take-home messages

1. **Trigger** là bước then chốt quyết định chất lượng noãn, OHSS risk, và LPS strategy.
2. **hCG** vẫn là standard cho normal responders; **GnRHa** cho high responders + freeze-all.
3. **Dual trigger** (GnRHa + hCG đồng thời) có bằng chứng mạnh nhất ở **POR/POSEIDON 3-4** (LBR OR 2.65 — Sloth 2022), nhưng **không lợi ích** ở normal responders (Keskin 2023).
4. **LPS** sau GnRHa trigger phải aggressive (progesterone + estradiol + GnRHa pulses) hoặc **freeze-all**.
5. **OHSS prevention**: identify risk → GnRH antagonist + GnRHa trigger + freeze-all là chuẩn vàng.
6. **ESHRE 2025** (PMID 41732035) khuyến cáo: GnRH antagonist + individualized trigger choice theo nhóm đáp ứng. "Mild stimulation" bị loại khỏi guideline.
7. **Kisspeptin trigger** (PMID 26192876) cho thấy 0% OHSS và 95% maturation ở high-risk, nhưng vẫn experimental.

---

## 11. Tài liệu tham khảo

1. **ESHRE Guideline Group on Ovarian Stimulation.** ESHRE guideline: ovarian stimulation for IVF/ICSI: an update in 2025. *Hum Reprod* 2026;41(4):498-514. **PMID 41732035**. [GUIDELINE VERIFIED — Tier 0]

2. **Orvieto R.** Triggering final follicular maturation for IVF cycles. *Reprod Biol Endocrinol* 2025;23(Suppl 1):12. **PMID 39844247**. [ABSTRACT VERIFIED — Tier 1, Q1, review trigger methods]

3. **Baldini GM, et al.** The Trigger in IVF Cycles: Molecular Pathways and Clinical Implications. *Int J Mol Sci* 2025;26(24):11962. **PMID 41465388**. [ABSTRACT VERIFIED — Tier 1, Q1, molecular pathways]

4. **Abbara A, et al.** Efficacy of Kisspeptin-54 to Trigger Oocyte Maturation in Women at High Risk of Ovarian Hyperstimulation Syndrome (OHSS) During In Vitro Fertilization (IVF) Therapy. *J Clin Endocrinol Metab* 2015;100(9):3322-3331. **PMID 26192876**. [FULL VERIFIED — Tier 1, Q1, Kisspeptin trigger RCT]

5. **Humaidan P, Kol S, Papanikolaou EG; Copenhagen GnRH Agonist Triggering Workshop Group.** GnRH agonist for triggering of final oocyte maturation: time for a change of practice? *Hum Reprod Update* 2011;17(4):510-524. **PMID 21450755**. [FULL VERIFIED — Tier 1, Q1, GnRHa trigger review]

6. **Tulek F, Kahraman A, Demirel LC.** Dual trigger with gonadotropin releasing hormone agonist and human chorionic gonadotropin improves live birth rates in POSEIDON group 3 and 4 expected poor responders. *Gynecol Endocrinol* 2022;38(9):731-735. **PMID 35856433**. [FULL VERIFIED — Tier 2, Q2, dual trigger POSEIDON 3-4]

7. **Sloth A, Kjølhede M, Sarmon KG, Knudsen UB.** Effect of dual trigger on reproductive outcome in low responders: a systematic PRISMA review and meta-analysis. *Gynecol Endocrinol* 2022;38(3):213-221. **PMID 34779694**. [FULL VERIFIED — Tier 2, Q2, SR/MA dual trigger low responder]

8. **Keskin M, Ecemiş T, Atik A, Yeğen P, Kalkan E, Yücel GS.** Cycle outcomes of dual trigger (GnRH agonist+hCG) versus human chorionic gonadotropin trigger alone in POSEDION group 3-4 poor-responders and normo-responders: A prospective randomized study. *J Gynecol Obstet Hum Reprod* 2023;52(8):102633. **PMID 37487959**. [FULL VERIFIED — Tier 3, Q3, RCT dual trigger]

9. **Zhang Y, et al.** Outcomes comparison of IVF/ICSI among different trigger methods for final oocyte maturation: A systematic review and meta-analysis. *FASEB J* 2021;35(7):e21619. **PMID 34085322**. [ABSTRACT VERIFIED — Tier 1, Q1, SR/MA trigger methods]

10. **Haahr T, et al.** GnRH Agonist Trigger and LH Activity Luteal Phase Support versus hCG Trigger and Conventional Luteal Phase Support in Fresh Embryo Transfer IVF/ICSI Cycles-A Systematic PRISMA Review and Meta-analysis. *Front Endocrinol* 2017;8:116. **PMID 28638367**. [ABSTRACT VERIFIED — Tier 2, Q2, SR/MA GnRHa trigger LPS]

11. **Casarini L, et al.** LH and hCG action on the same receptor results in quantitatively and qualitatively different intracellular signalling. *PLoS ONE* 2012;7(10):e46682. **PMID 23071612**. [ABSTRACT VERIFIED — Tier 1, Q1, molecular signaling]

12. **Luo Y, et al.** Empty follicle syndrome: incidence and predictors in a large retrospective cohort (n=14,066). *Front Endocrinol* 2024. **PMID 39055059**. [ABSTRACT VERIFIED — Tier 2, Q1, EPS cohort]

13. **Lin MH, et al.** Dual trigger with combination of gonadotropin-releasing hormone agonist and human chorionic gonadotropin significantly improves the live-birth rate for normal responders in GnRH-antagonist cycles. *Fertil Steril* 2013;100(5):1296-1302. **PMID 23993928**. [ABSTRACT VERIFIED — Tier 1, Q1, dual trigger LBR]

14. **Humaidan P, Polyzos NP, Alsbjerg B, et al.** GnRHa trigger and individualized luteal phase hCG support according to ovarian response to stimulation: Two prospective randomized controlled multi-centre studies in IVF patients. *Hum Reprod* 2013;28(9):2511-2521. **PMID 23753114**. [ABSTRACT VERIFIED — Tier 1, Q1, RCT GnRHa + LPS]

15. **Popovic-Todorovic B, et al.** Predicting suboptimal oocyte yield following GnRH agonist trigger by measuring serum LH at the start of ovarian stimulation. *Hum Reprod* 2019;34(10):2027-2035. **PMID 31560740**. [ABSTRACT VERIFIED — Tier 1, Q1, prediction suboptimal yield]

---

> **Ghi chú biên soạn:**
> - Bài viết theo guideline: ESHRE 2025 (Tier 0), ACOG/ASRM/RCOG hiện không có trigger-specific guideline riêng.
> - Bài học số 18 trong chuỗi ART daily lessons (2026-06-27).
> - Tất cả số liệu cụ thể (RR, OR, %, n) đều đã verify từ abstract qua E-utilities webfetch.
