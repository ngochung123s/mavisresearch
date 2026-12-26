# BÀI HỌC Y KHOA: THUẬT TOÁN SÀNG LỌC & DỰ PHÒNG TIỀN SẢN GIẬT
**Ngày:** 2026-12-05 | **Chuyên khoa:** Sản phụ khoa (Obstetrics) | **Đối tượng:** Bác sĩ, học viên sau đại học và người học mất gốc cần học từ nền tảng

---

## 0. TỔNG QUAN — VÌ SAO BÀI NÀY QUAN TRỌNG?

&emsp;Tiền sản giật (preeclampsia) là rối loạn tăng huyết áp thai kỳ nguy hiểm nhất mà bác sĩ sản khoa gặp hàng ngày, vì nó vừa có thể âm thầm không triệu chứng trong nhiều tuần, vừa có thể chuyển thành sản giật co giật, vỡ gan, suy thận và tử vong trong vài giờ.

&emsp;Bài này dạy đúng 1 câu hỏi trung tâm: làm sao phát hiện sớm thai phụ nào sẽ bị tiền sản giật sinh non, và làm sao dự phòng bằng aspirin đúng người, đúng liều, đúng thời điểm.

&emsp;Điểm khác biệt lớn nhất của bài này so với cách học truyền thống là thứ tự tư duy bị đảo ngược: thay vì chờ huyết áp tăng rồi mới xử trí, bài này dạy sàng lọc ở quý 1 (11–13 tuần) khi thai phụ còn hoàn toàn khỏe mạnh, rồi can thiệp dự phòng trước khi bệnh khởi phát.

&emsp;Tiền sản giật gặp ở 2–5% thai kỳ trên toàn thế giới theo FIGO 2019, và 2–8% thai kỳ theo ACOG 2020.

&emsp;Mỗi năm trên thế giới có 76.000 thai phụ và 500.000 trẻ sơ sinh tử vong vì tiền sản giật theo FIGO 2019.

&emsp;Ở Hoa Kỳ, tiền sản giật gặp ở khoảng 4% thai kỳ và gây ra 6% số ca sinh non cùng 19% số ca sinh non có chỉ định y khoa theo USPSTF 2021.

&emsp;Nguy hiểm không dừng ở lúc sinh: thai phụ từng bị tiền sản giật sinh non giảm trung bình 10 năm tuổi thọ theo FIGO 2019, chủ yếu vì bệnh tim mạch, đột quỵ và suy thận về sau.

&emsp;Tin tốt là tiền sản giật sinh non có thể dự phòng được: thử nghiệm ASPRE cho thấy aspirin 150 mg mỗi đêm, bắt đầu 11–14 tuần và dùng tới 36 tuần, làm giảm 62% tiền sản giật sinh non ở nhóm nguy cơ cao theo Rolnik 2017.

&emsp;Vấn đề là aspirin chỉ có tác dụng khi bắt đầu sớm và đúng người: bắt đầu sau 16 tuần thì hiệu quả mất gần hết, và cho tất cả thai phụ uống aspirin thì vừa lãng phí vừa không thêm lợi ích theo FIGO 2019.

&emsp;Vì vậy toàn bộ bài này xoay quanh 1 thuật toán duy nhất: sàng lọc quý 1 bằng xét nghiệm kết hợp (triple test) → phân tầng nguy cơ → aspirin cho nhóm nguy cơ cao → theo dõi nhóm còn lại.

&emsp;Học xong bài này, người học phải tự trả lời được 3 câu hỏi tại phòng khám: thai phụ này có nguy cơ cao không, đo những gì ở 11–13 tuần, và cho aspirin liều nào từ khi nào tới khi nào.

**Mục tiêu của bài:**

- Giải thích được chuỗi cơ chế 2 giai đoạn của tiền sản giật, từ xâm nhập tế bào nuôi nông tới rối loạn chức năng nội mô toàn thân.
- Chẩn đoán được tiền sản giật theo định nghĩa ISSHP 2018 và phân biệt được với tăng huyết áp thai kỳ, tăng huyết áp mạn và tăng huyết áp mạn chồng tiền sản giật.
- Tính được nguy cơ tiền sản giật sinh non bằng thuật toán sàng lọc quý 1 của Fetal Medicine Foundation (FMF), gồm yếu tố mẹ, huyết áp động mạch trung bình (MAP), yếu tố tăng trưởng nhau thai (PlGF) và chỉ số xung động mạch tử cung (UtA-PI).
- Kê được aspirin dự phòng đúng liều, đúng thời điểm, đúng đối tượng theo FIGO 2019, ACOG 2020, NICE 2019 và USPSTF 2021, và biết khi nào cần theo dõi sát vì aspirin có thể kém hiệu quả.
- Dùng được xét nghiệm PlGF và tỉ số sFlt-1/PlGF để loại trừ tiền sản giật ngắn hạn ở thai phụ nghi ngờ sau 20 tuần, và xử trí được tiền sản giật nặng khi đã chẩn đoán.

> **TIÊU CHUẨN BẮT BUỘC — DẠY TỪ GỐC, KHÔNG GIỚI HẠN ĐỘ DÀI:** Viết để một người học mất gốc vẫn theo được. Trước khi dùng một thuật ngữ, chữ viết tắt, chỉ số, cơ quan, cơ chế, thủ thuật hoặc quyết định điều trị lần đầu, phải giải thích bằng tiếng Việt đơn giản: **nó là gì → bình thường hoạt động ra sao → vì sao bất thường này quan trọng → nhận ra bằng cách nào → làm gì tiếp theo**. Sau lần giải thích đầu tiên, mới dùng viết tắt/thuật ngữ ngắn. Không dùng “rõ ràng”, “thường quy”, “theo protocol” hoặc danh sách bước trần nếu chưa giải thích lý do và ý nghĩa của hành động. Độ dài không có giới hạn tối đa: tiếp tục viết khi còn một mắt xích cần thiết để người học hiểu hoặc ra quyết định an toàn; ưu tiên chia nhỏ bằng tiêu đề, ví dụ và checkpoint thay vì cắt bỏ nền tảng.

> **CÁCH GIẢI THÍCH BẮT BUỘC CHO MỖI QUY TRÌNH:** Mỗi xét nghiệm, thang điểm, thuốc, thủ thuật hoặc algorithm phải ghi theo thứ tự: **mục tiêu → khi nào dùng/không dùng → cần chuẩn bị/đầu vào gì → làm hoặc đọc kết quả như thế nào → kết quả thay đổi quyết định ra sao → bẫy/an toàn → khi nào chuyển tuyến**. Chi tiết liều, đường dùng, trình tự và thời điểm phải có nguồn xác minh; không lấp chỗ trống bằng suy đoán.

### 📋 TRƯỚC KHI ĐỌC — NỀN TẢNG CẦN DÙNG

> Để hiểu bài này, người học nên đã biết:
> - Huyết áp là gì và cách đo huyết áp đúng (tâm thu, tâm trương, huyết áp động mạch trung bình).
> - Nhau thai làm nhiệm vụ gì trong thai kỳ, và động mạch tử cung cấp máu cho nhau như thế nào.
> - Tam cá nguyệt (quý 1, quý 2, quý 3) tính theo tuần thai như thế nào.
>
> **Không được chặn việc học vì thiếu prerequisite.** Nếu bài tiên quyết chưa có hoặc người học chưa nắm, mục `### 0.1 Nền tảng tối thiểu cần dùng ngay` dưới đây dạy đủ khái niệm nền để hiểu bài hiện tại.

### 0.1 Nền tảng tối thiểu cần dùng ngay

&emsp;Huyết áp là áp lực máu tác động lên thành động mạch, ghi bằng 2 con số: huyết áp tâm thu (systolic blood pressure, viết tắt sBP) là áp lực lúc tim bóp, huyết áp tâm trương (diastolic blood pressure, viết tắt dBP) là áp lực lúc tim giãn.

&emsp;Huyết áp động mạch trung bình (mean arterial pressure, viết tắt MAP) là huyết áp trung bình trong 1 chu kỳ tim, tính bằng công thức MAP = dBP + (sBP − dBP) / 3.

&emsp;Ví dụ: thai phụ có huyết áp 120/80 mmHg thì MAP = 80 + (120 − 80) / 3 = 93 mmHg.

&emsp;MAP quan trọng trong bài này vì nó phản ánh sức cản mạch toàn thân tốt hơn từng con số tâm thu hay tâm trương riêng lẻ, và MAP tăng sớm là dấu hiệu đầu tiên của tiền sản giật.

&emsp;Nhau thai (placenta) là cơ quan tạm thời nối mẹ với thai, có 2 mặt: mặt thai cho dây rốn bám vào, mặt mẹ bám vào thành tử cung và nhận máu từ động mạch xoắn (spiral arteries) của mẹ.

&emsp;Động mạch xoắn là các nhánh nhỏ của động mạch tử cung (uterine artery) xuyên qua cơ tử cung rồi mở vào khoang gian nhung mao (intervillous space), nơi máu mẹ tắm quanh các nhung mao (villi) để trao đổi oxy và dưỡng chất với máu thai.

&emsp;Tế bào nuôi (trophoblast) là lớp tế bào của phôi tạo nên nhau thai, gồm 2 loại chính: tế bào nuôi hợp bào (syncytiotrophoblast) phủ mặt ngoài nhung mao và trực tiếp tiếp xúc máu mẹ, tế bào nuôi ngoài nhung mao (extravillous trophoblast) rời khỏi nhung mao và xâm nhập vào thành tử cung.

&emsp;Tuần thai tính từ ngày đầu kỳ kinh cuối, quý 1 là tới hết 13 tuần 6 ngày, quý 2 là 14–27 tuần 6 ngày, quý 3 là từ 28 tuần tới lúc sinh.

&emsp;Tiền sản giật sinh non (preterm preeclampsia) nghĩa là tiền sản giật mà thai phụ phải sinh trước 37 tuần vì bệnh, còn tiền sản giật khởi phát sớm (early-onset preeclampsia) là sinh trước 34 tuần.

&emsp;Hai khái niệm này không đồng nhất: 1 thai phụ có thể vừa khởi phát sớm vừa sinh non, nhưng cũng có thai phụ sinh non vì lý do khác mà không phải tiền sản giật.

&emsp;Yếu tố tăng trưởng nhau thai (placental growth factor, viết tắt PlGF) là 1 protein do tế bào nuôi tiết ra, giúp tạo mạch máu mới ở nhau thai.

&emsp;Yếu tố kháng sinh mạch hòa tan (soluble fms-like tyrosine kinase-1, viết tắt sFlt-1) là 1 protein do nhau thai tiết ra khi thiếu oxy, có tác dụng bẫy và vô hiệu hóa PlGF cùng yếu tố tăng trưởng nội mô mạch máu (vascular endothelial growth factor, viết tắt VEGF).

&emsp;Nội mô (endothelium) là lớp tế bào lót mặt trong lòng mạch máu, giữ cho mạch trơn láng, không đông máu bất thường và điều hòa co giãn mạch.

&emsp;Khi nội mô bị tổn thương toàn thân, mạch co thắt gây tăng huyết áp, thành mạch rò rỉ gây phù và protein thoát ra nước tiểu, tiểu cầu bị tiêu thụ gây giảm tiểu cầu.

&emsp;Protein niệu (proteinuria) nghĩa là có protein trong nước tiểu với lượng bất thường, là dấu hiệu thận đã bị tổn thương.

&emsp;Chỉ số xung (pulsatility index, viết tắt PI) của động mạch tử cung (uterine artery pulsatility index, viết tắt UtA-PI) là con số đo sức cản dòng máu qua động mạch tử cung bằng siêu âm Doppler, UtA-PI càng cao thì sức cản càng lớn và máu tới nhau càng ít.

---

## 1. ĐỊNH NGHĨA & PHÂN LOẠI TĂNG HUYẾT ÁP THAI KỲ

### 1.0 Nền tảng: Sinh lý bình thường — đủ để hiểu bài này

> **Phân biệt 2 loại nội dung trong bài:**
>
> **Loại 1 — Kiến thức sinh lý/giải phẫu/khái niệm consensus** (không tranh cãi, ổn định ≥10 năm):
> Viết tự do, KHÔNG gán nhãn verification và KHÔNG cần PMID (đây là kiến thức textbook/nền tảng).
>
> **Loại 2 — Claim số liệu định lượng / ngưỡng / protocol / khuyến cáo guideline**:
> Bắt buộc PMID/guideline evidence + 1 trong 5 nhãn verification chuẩn:
> `[FETCHED]`, `[ABSTRACT VERIFIED]`, `[DATA VERIFIED]`, `[FULL TEXT VERIFIED]`, `[GUIDELINE VERIFIED]`.

&emsp;Trong thai kỳ bình thường, huyết áp của thai phụ thường giảm nhẹ ở quý 2 rồi trở lại mức trước thai ở quý 3, vì mạch máu toàn thân giãn ra dưới tác dụng của progesterone và hệ mạch nhau thai có sức cản thấp.

&emsp;Thể tích máu mẹ tăng khoảng 40–50% trong thai kỳ, tim phải bóp mạnh hơn để bơm đủ máu cho cả mẹ lẫn nhau thai, nhưng huyết áp không tăng vì sức cản mạch giảm bù trừ.

&emsp;Thận thai phụ lọc máu nhiều hơn bình thường: mức lọc cầu thận tăng khoảng 50%, vì vậy creatinine máu của thai phụ bình thường thấp hơn người không mang thai, thường dưới 0,8 mg/dL.

&emsp;Gan thai phụ bình thường không tăng men gan, tiểu cầu bình thường, và nước tiểu không có protein đáng kể (dưới 300 mg trong 24 giờ).

&emsp;Nhau thai bình thường tiết ra vừa đủ PlGF để nuôi mạch máu nhau, và chỉ tiết rất ít sFlt-1, vì vậy nội mô mạch máu mẹ vẫn trơn láng và huyết áp ổn định suốt thai kỳ.

&emsp;Khi bất kỳ mắt xích nào trong hệ này hỏng — nhau thiếu máu, sFlt-1 tăng vọt, nội mô tổn thương — thì huyết áp tăng, thận rò protein, gan tổn thương và tiểu cầu giảm, tức là bức tranh lâm sàng của tiền sản giật.

### 1.1. Định nghĩa tiền sản giật theo ISSHP 2018 [CỐT LÕI]

&emsp;Tiền sản giật (preeclampsia, viết tắt PE) được chẩn đoán khi thai phụ trước đó huyết áp bình thường, xuất hiện tăng huyết áp mới từ sau 20 tuần thai, kèm theo 1 trong các bằng chứng tổn thương cơ quan mới xuất hiện theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Tăng huyết áp mới nghĩa là huyết áp tâm thu ≥140 mmHg hoặc huyết áp tâm trương ≥90 mmHg, đo 2 lần cách nhau ít nhất 4 giờ, ở thai phụ trước đó huyết áp bình thường theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Ngoại lệ: huyết áp tâm thu ≥160 mmHg hoặc huyết áp tâm trương ≥110 mmHg chỉ cần đo lại sau vài phút là đủ để xác nhận, vì mức này đã là tăng huyết áp nặng và không được phép chờ 4 giờ theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Điểm mới quan trọng nhất của định nghĩa ISSHP 2018 là protein niệu KHÔNG còn bắt buộc: tiền sản giật được chẩn đoán ngay cả khi không có protein niệu, miễn là có bằng chứng tổn thương cơ quan khác theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Các bằng chứng tổn thương cơ quan được chấp nhận gồm 3 nhóm: protein niệu, rối loạn chức năng cơ quan mẹ, và rối loạn chức năng nhau thai–tử cung theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Protein niệu được tính là có khi tỉ số protein/creatinine niệu ≥30 mg/mmol, hoặc protein niệu 24 giờ ≥300 mg, hoặc que thử nước tiểu (dipstick) ≥2+ nếu không làm được tỉ số protein/creatinine theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Rối loạn chức năng thận được tính khi creatinine máu ≥90 micromol/L (tương đương 1 mg/dL), là ngưỡng thấp hơn nhiều so với ngưỡng suy thận ở người không mang thai, vì thận thai phụ bình thường lọc mạnh hơn theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Rối loạn chức năng gan được tính khi men gan ALT hoặc AST >40 IU/L, kèm hoặc không kèm đau hạ sườn phải hay đau thượng vị theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Rối loạn thần kinh được tính khi có sản giật (co giật), thay đổi ý thức, mù, đột quỵ, phản xạ clonus, đau đầu nặng hoặc rối loạn thị trường kéo dài theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Rối loạn huyết học được tính khi tiểu cầu <150.000/microL, đông máu rải rác trong lòng mạch (DIC) hoặc tan huyết theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Rối loạn chức năng nhau thai–tử cung được tính khi có thai chậm tăng trưởng trong tử cung (fetal growth restriction, viết tắt FGR), sóng Doppler động mạch rốn bất thường hoặc thai chết lưu theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Ví dụ: thai phụ 30 tuần, huyết áp 150/100 mmHg đo 2 lần cách nhau 5 giờ, tiểu cầu 120.000/microL, không có protein niệu — vẫn chẩn đoán tiền sản giật, vì đã đủ tăng huyết áp mới sau 20 tuần kèm giảm tiểu cầu.

&emsp;Ví dụ ngược: thai phụ 28 tuần, huyết áp 145/95 mmHg 1 lần duy nhất rồi đo lại bình thường, không protein niệu, xét nghiệm bình thường — chưa đủ chẩn đoán, cần đo lại và theo dõi sát thay vì gắn nhãn tiền sản giật vội.

> ⚠️ HỌC VIÊN HAY NHẦM: Nhiều người học vẫn nghĩ tiền sản giật bắt buộc phải có protein niệu, vì định nghĩa cũ trước năm 2013 yêu cầu như vậy. Định nghĩa ISSHP 2018 đã bỏ yêu cầu này: 1 thai phụ tăng huyết áp kèm đau đầu nặng không đáp ứng thuốc giảm đau vẫn là tiền sản giật dù nước tiểu hoàn toàn bình thường.

### 1.2. Phân loại tăng huyết áp thai kỳ và phân loại tiền sản giật theo thời điểm

&emsp;Tăng huyết áp thai kỳ chia làm 4 thể theo ISSHP 2018 và ACOG 2020, và việc phân biệt 4 thể này quyết định toàn bộ chiến lược theo dõi và thời điểm sinh.

&emsp;Tăng huyết áp mạn (chronic hypertension) là tăng huyết áp đã có từ trước thai hoặc phát hiện trước 20 tuần thai, với huyết áp ≥140/90 mmHg theo ACOG 2019 [GUIDELINE VERIFIED].

&emsp;Tăng huyết áp mạn gặp ở 0,9–1,5% thai phụ, và tỉ lệ này tăng 67% trong giai đoạn 2000–2009 theo ACOG 2019 [ABSTRACT VERIFIED].

&emsp;Tăng huyết áp thai kỳ (gestational hypertension) là tăng huyết áp mới xuất hiện sau 20 tuần, KHÔNG kèm protein niệu hay tổn thương cơ quan khác theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Tăng huyết áp thai kỳ có thể là giai đoạn đầu của tiền sản giật: khoảng 1/4 số thai phụ tăng huyết áp thai kỳ sẽ tiến triển thành tiền sản giật, vì vậy nhóm này không được coi là lành tính.

&emsp;Tiền sản giật là tăng huyết áp mới sau 20 tuần kèm protein niệu hoặc tổn thương cơ quan như mục 1.1, và tăng huyết áp mạn chồng tiền sản giật (superimposed preeclampsia) là thai phụ đã tăng huyết áp mạn từ trước, rồi sau 20 tuần xuất hiện thêm protein niệu mới hoặc tổn thương cơ quan mới, hoặc huyết áp tăng vọt khó kiểm soát theo ISSHP 2018 [GUIDELINE VERIFIED].

&emsp;Tăng huyết áp mạn chồng tiền sản giật là thể nặng nhất trong 4 thể, vì thai phụ vừa có bệnh mạch mạn tính vừa có thêm tổn thương nhau cấp tính, nguy cơ biến chứng mẹ và thai đều cao nhất.

&emsp;Tiền sản giật lại chia nhỏ theo thời điểm phải sinh: khởi phát sớm (early-onset) là sinh trước 34 tuần, sinh non (preterm) là sinh trước 37 tuần, khởi phát muộn (late-onset) là sinh từ 34 tuần trở đi, đủ tháng (term) là sinh từ 37 tuần trở đi theo FIGO 2019 [ABSTRACT VERIFIED].

&emsp;Các phân loại này không loại trừ nhau: 1 thai phụ sinh ở 32 tuần vì tiền sản giật vừa là khởi phát sớm vừa là sinh non theo FIGO 2019 [ABSTRACT VERIFIED].

&emsp;Vì sao phải phân loại theo thời điểm: tiền sản giật khởi phát sớm liên quan chặt với nhau bất thường nặng và tiên lượng xấu nhất, trong khi tiền sản giật đủ tháng thường liên quan nhiều hơn tới yếu tố mẹ và tiên lượng tốt hơn theo FIGO 2019 [ABSTRACT VERIFIED].

&emsp;Mục tiêu chính của sàng lọc quý 1 và aspirin dự phòng là tiền sản giật sinh non, vì đây là nhóm gây tử vong chu sinh, thai chậm tăng trưởng, loạn sản phế quản phổi và bại não nhiều nhất theo FIGO 2019 [ABSTRACT VERIFIED].

| Thể tăng huyết áp | Thời điểm xuất hiện | Protein niệu / tổn thương cơ quan |
|---|---|---|
| Tăng huyết áp mạn | Trước thai hoặc trước 20 tuần | Không có tiêu chí mới sau 20 tuần |
| Tăng huyết áp thai kỳ | Sau 20 tuần | Không có |
| Tiền sản giật | Sau 20 tuần | Có, 1 trong 3 nhóm ở mục 1.1 |
| Tăng huyết áp mạn chồng tiền sản giật | Tăng huyết áp có từ trước, nặng thêm sau 20 tuần | Có thêm mới sau 20 tuần |

### 1.3. Tiền sản giật nặng và hội chứng HELLP [CỐT LÕI]

&emsp;Tiền sản giật nặng (preeclampsia with severe features) là tiền sản giật kèm theo ít nhất 1 dấu hiệu nặng, và sự có mặt của bất kỳ dấu hiệu nào cũng đổi toàn bộ mức độ khẩn cấp của ca bệnh theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Huyết áp nặng là huyết áp tâm thu ≥160 mmHg hoặc huyết áp tâm trương ≥110 mmHg đo 2 lần cách nhau ít nhất 4 giờ, trừ khi đã dùng thuốc hạ huyết áp trước lần đo thứ 2 theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Tiểu cầu giảm nặng là tiểu cầu <100.000/microL theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Men gan tăng gấp 2 lần giới hạn trên bình thường, hoặc đau hạ sườn phải dữ dội dai dẳng, hoặc đau thượng vị dữ dội không giải thích được bằng chẩn đoán khác, đều là dấu hiệu nặng theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Suy thận tiến triển là creatinine máu >1,1 mg/dL hoặc tăng gấp 2 lần so với creatinine nền của thai phụ, khi không có bệnh thận khác giải thích được theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Phù phổi là dấu hiệu nặng, vì nó nghĩa là tim và mạch phổi đã không còn bù trừ được tình trạng tăng sức cản và rò rỉ mao mạch theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Triệu chứng thần kinh mới là đau đầu nặng không đáp ứng thuốc giảm đau hoặc rối loạn thị giác mới xuất hiện, và sản giật (co giật toàn thể) là biến chứng thần kinh nặng nhất theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;Hội chứng HELLP là biến thể nặng của tiền sản giật, tên viết tắt từ 3 chữ: H là tan huyết (hemolysis), EL là tăng men gan (elevated liver enzymes), LP là tiểu cầu thấp (low platelets).

&emsp;HELLP có thể xuất hiện mà huyết áp chỉ tăng nhẹ hoặc protein niệu ít, vì vậy 1 thai phụ đau hạ sườn phải dữ dội kèm tiểu cầu giảm vẫn phải nghĩ tới HELLP dù huyết áp chỉ 140/90 mmHg.

&emsp;Ví dụ: thai phụ 34 tuần, huyết áp 170/115 mmHg, đau đầu dữ dội, nhìn mờ, tiểu cầu 85.000/microL — đây là tiền sản giật nặng với 3 dấu hiệu nặng cùng lúc, cần nhập viện và xử trí cấp cứu ngay, không được hẹn tái khám ngoại trú.

&emsp;Ví dụ: thai phụ 36 tuần, huyết áp 145/92 mmHg, men gan AST 120 IU/L (gấp khoảng 3 lần bình thường), tiểu cầu 90.000/microL, đau hạ sườn phải — đây là HELLP dù huyết áp chưa tới ngưỡng nặng, vẫn là ca nặng cần nhập viện.

> ⚠️ HỌC VIÊN HAY NHẦM: Huyết áp 160/110 mmHg không tự động đồng nghĩa tiền sản giật nặng nếu chỉ đo 1 lần duy nhất rồi hạ xuống. ACOG 2020 yêu cầu 2 lần đo cách nhau ít nhất 4 giờ, trừ khi đã phải dùng thuốc hạ huyết áp ngay vì mức quá cao.

### 🛑 DỪNG 1 PHÚT — TỰ KIỂM TRA

> 1. Thai phụ 32 tuần, huyết áp 150/100 mmHg 2 lần cách nhau 5 giờ, không protein niệu nhưng tiểu cầu 130.000/microL — có chẩn đoán tiền sản giật được không, vì sao?
> 2. Vì sao tiền sản giật khởi phát sớm lại nguy hiểm hơn tiền sản giật đủ tháng?
>
> *(Đáp án: 1. Có, vì đã đủ tăng huyết áp mới sau 20 tuần kèm giảm tiểu cầu dưới 150.000/microL, là 1 trong các bằng chứng tổn thương cơ quan theo ISSHP 2018, protein niệu không bắt buộc. 2. Vì khởi phát sớm liên quan nhau bất thường nặng hơn, thai phải sinh non hơn, nguy cơ tử vong chu sinh, thai chậm tăng trưởng và biến chứng lâu dài đều cao hơn.)*

---

## 2. SINH LÝ & CƠ CHẾ BỆNH SINH

### 2.1. Bình thường: nhau thai làm việc ra sao

&emsp;Nhau thai bình thường là 1 cơ quan có sức cản mạch rất thấp, nhận khoảng 500–700 mL máu mẹ mỗi phút vào cuối thai kỳ mà không làm huyết áp mẹ tăng.

&emsp;Để đạt được điều đó, tế bào nuôi ngoài nhung mao phải xâm nhập sâu vào thành tử cung trong 2 đợt: đợt 1 vào khoảng 8–10 tuần thai, đợt 2 vào khoảng 16–18 tuần thai.

&emsp;Trong quá trình xâm nhập, tế bào nuôi phá hủy lớp cơ trơn và lớp nội mô của động mạch xoắn, biến các động mạch nhỏ, co thắt được thành các ống lớn, cứng, không co thắt được.

&emsp;Sau tái cấu trúc, động mạch xoắn có đường kính tăng gấp 5–10 lần, máu mẹ chảy vào khoang gian nhung mao với áp lực thấp và lưu lượng lớn, ổn định suốt thai kỳ.

&emsp;Đồng thời, tế bào nuôi hợp bào tiết ra PlGF và VEGF để nuôi dưỡng mạng mạch máu nhau, giữ nội mô mạch máu mẹ khỏe mạnh và không bị co thắt bất thường.

&emsp;Hệ quả là huyết áp mẹ ổn định, thận lọc tốt, gan không tổn thương, tiểu cầu không bị tiêu thụ, và thai nhận đủ oxy cùng dưỡng chất để tăng trưởng.

### 2.2. Chuỗi 1: Xâm nhập tế bào nuôi nông và tái cấu trúc động mạch xoắn thất bại [CỐT LÕI]

&emsp;**Tầng 1 — Cơ chế phân tử và tế bào:** Tế bào nuôi ngoài nhung mao bình thường phải chuyển dạng từ biểu mô sang trung mô, giảm phân tử bám dính E-cadherin và tăng integrin alpha-1, rồi di chuyển sâu vào thành tử cung.

&emsp;Ở thai phụ sẽ bị tiền sản giật, quá trình chuyển dạng này không hoàn chỉnh: tế bào nuôi chỉ xâm nhập tới lớp nông của cơ tử cung mà không tới được lớp sâu, và không phá hủy được lớp cơ trơn của động mạch xoắn.

&emsp;**Tầng 2 — Tổn thương mô và cơ quan:** Động mạch xoắn giữ nguyên đường kính nhỏ và lớp cơ trơn co thắt được, vì vậy máu mẹ vào nhau bị hạn chế, chảy ngắt quãng với áp lực cao thay vì chảy đều với áp lực thấp.

&emsp;Nhau thai rơi vào tình trạng thiếu máu từng đợt, xen kẽ thiếu oxy và tái tưới máu, gây stress oxy hóa mạn tính ở tế bào nuôi.

&emsp;**Tầng 3 — Biến đổi lâm sàng và xét nghiệm:** Thiếu máu nhau chưa gây triệu chứng gì cho mẹ ở quý 1, nhưng đã làm thay đổi các dấu ấn sinh học: PlGF máu mẹ giảm, PAPP-A giảm nhẹ, và UtA-PI tăng vì sức cản động mạch tử cung còn cao.

&emsp;Chính vì vậy các dấu ấn này đo được ở 11–13 tuần, trước khi huyết áp tăng nhiều tuần, và đó là cơ sở sinh học của sàng lọc quý 1.

&emsp;**Tầng 4 — Vì sao chọn can thiệp ở đây:** Giai đoạn xâm nhập tế bào nuôi diễn ra từ 8 tới 18 tuần, vì vậy can thiệp dự phòng chỉ có ý nghĩa khi bắt đầu trong cửa sổ này, tức là trước 16 tuần.

&emsp;Aspirin bắt đầu sau 16 tuần thì động mạch xoắn đã tái cấu trúc xong hoặc đã hỏng xong, không còn gì để sửa, và đây là lý do cốt lõi giải thích vì sao mọi phân tích gộp đều thấy aspirin muộn mất tác dụng.

&emsp;**Tầng 5 — Phản chứng và hậu quả nếu chọn sai:** Nếu chờ tới khi huyết áp tăng mới can thiệp thì đã muộn 1 giai đoạn: lúc đó tổn thương nội mô toàn thân đã xảy ra, aspirin không còn sửa được gốc rễ, chỉ còn cách sinh sớm để cứu mẹ.

```text
Tế bào nuôi xâm nhập nông (8–18 tuần)
  → Động mạch xoắn giữ lớp cơ trơn, đường kính nhỏ
  → Máu mẹ vào nhau ít, ngắt quãng, áp lực cao
  → Nhau thiếu máu từng đợt + stress oxy hóa
  → Giai đoạn 1 hoàn tất: nhau bệnh, mẹ chưa có triệu chứng
```

```text
Bình thường: tế bào nuôi xâm nhập sâu
  → Động mạch xoắn mất cơ trơn, đường kính lớn
  → Máu mẹ chảy đều, áp lực thấp, lưu lượng lớn
  → Nhau đủ oxy, PlGF bình thường, UtA-PI thấp
So sánh: tiền sản giật = xâm nhập nông → UtA-PI cao từ quý 1
```

![Sơ đồ nhau thai quý 1 (5–10 tuần thai): gai nhau (floating villi) với tế bào nuôi hợp bào (syncytiotrophoblast) phủ ngoài, tế bào nuôi ngoài nhung mao (extravillous trophoblast) tạo cột tế bào xâm nhập vào nội mạc tử cung, động mạch xoắn (A, màu đỏ) và tĩnh mạch (V) ở đáy. Nhãn tiếng Anh trong hình: STB = syncytiotrophoblast, VCTB = villous cytotrophoblast, CP = chorionic plate, IVS = intervillous space. Nguồn: Silini AR và cộng sự, Wikimedia Commons. Giấy phép: CC BY 4.0.](images/01_nhau_thai_quy_1.jpg)

&emsp;Hình trên cho thấy đúng vị trí quyết định của bệnh: cột tế bào nuôi ngoài nhung mao ở đáy hình phải xâm nhập sâu xuống nội mạc tử cung và mở rộng động mạch xoắn (ký hiệu A, màu đỏ).

&emsp;Khi cột tế bào này xâm nhập nông, động mạch xoắn không được mở rộng, và toàn bộ chuỗi bệnh sinh phía sau bắt đầu từ đây.

&emsp;Ví dụ: thai phụ 12 tuần, UtA-PI trung bình 2,4 (cao so với tuổi thai), PlGF thấp — hình ảnh Doppler này phản ánh đúng động mạch xoắn chưa tái cấu trúc, dù huyết áp lúc đó vẫn hoàn toàn bình thường.

### 2.3. Chuỗi 2: Nhau thiếu máu và mất cân bằng sinh mạch sFlt-1/PlGF [CỐT LÕI]

&emsp;**Tầng 1 — Cơ chế phân tử:** Nhau thiếu oxy kích hoạt yếu tố cảm ứng thiếu oxy (hypoxia-inducible factor, viết tắt HIF), làm tế bào nuôi hợp bào tăng tiết sFlt-1 và giảm tiết PlGF.

&emsp;Tỉ số sFlt-1/PlGF là 1 protein hòa tan giống thụ thể của VEGF, nó bẫy VEGF và PlGF đang lưu hành trong máu mẹ, khiến các yếu tố tạo mạch này không gắn được vào thụ thể thật trên nội mô.

&emsp;**Tầng 2 — Tác động lên tế bào và sinh lý bệnh:** Nội mô mạch máu mẹ mất tín hiệu VEGF và PlGF thì không duy trì được tính thấm bình thường, không sản xuất đủ chất giãn mạch nitric oxide (NO) và prostacyclin (PGI2), đồng thời tăng sản xuất chất co mạch endothelin-1.

&emsp;Kết quả là mạch máu toàn thân co thắt, tính thấm mao mạch tăng, tiểu cầu bị hoạt hóa và bám dính vào nội mô tổn thương.

&emsp;**Tầng 3 — Biến đổi lâm sàng và xét nghiệm:** Co thắt mạch toàn thân gây tăng huyết áp, rò rỉ mao mạch gây phù và protein thoát qua cầu thận gây protein niệu, hoạt hóa tiểu cầu gây giảm tiểu cầu, tổn thương gan gây tăng men gan.

&emsp;Trên xét nghiệm, PlGF máu mẹ giảm từ quý 1, sFlt-1 tăng rõ từ khoảng 20–24 tuần, và tỉ số sFlt-1/PlGF tăng vọt vài tuần trước khi triệu chứng lâm sàng xuất hiện.

&emsp;**Tầng 4 — Vì sao chọn xét nghiệm này:** Tỉ số sFlt-1/PlGF không dùng để sàng lọc quý 1, vì sFlt-1 lúc đó chưa tăng đủ rõ, mà dùng để đánh giá thai phụ đã nghi ngờ tiền sản giật sau 20 tuần: tỉ số thấp loại trừ bệnh ngắn hạn rất tốt, tỉ số cao cảnh báo bệnh sẽ xuất hiện sớm.

&emsp;**Tầng 5 — Phản chứng và hậu quả nếu hiểu sai:** Nếu coi sFlt-1/PlGF là xét nghiệm chẩn đoán tuyệt đối thì sẽ sai: tỉ số cao chỉ nói nguy cơ xuất hiện tiền sản giật trong 4 tuần tới là cao, không nói chắc chắn thai phụ đã bị tiền sản giật ngay lúc này, vì giá trị dự báo dương tính chỉ khoảng 36,7% theo Zeisler 2016 [DATA VERIFIED].

```text
Nhau thiếu máu từng đợt (stress oxy hóa)
  → Tế bào nuôi tăng tiết sFlt-1, giảm tiết PlGF
  → sFlt-1 bẫy VEGF + PlGF trong máu mẹ
  → Nội mô mất tín hiệu tạo mạch, giảm NO + PGI2
  → Mạch co thắt + tăng tính thấm + hoạt hóa tiểu cầu
  → Tăng huyết áp + protein niệu + giảm tiểu cầu
```

```text
Quý 1 (11–13 tuần): PlGF giảm, PAPP-A giảm nhẹ, sFlt-1 chưa tăng rõ
  → Dấu ấn sàng lọc quý 1 = PlGF + PAPP-A + MAP + UtA-PI
Quý 2–3 (sau 20 tuần): sFlt-1 tăng vọt, PlGF giảm sâu
  → Dấu ấn chẩn đoán sau 20 tuần = tỉ số sFlt-1/PlGF
```

&emsp;Ví dụ: thai phụ 30 tuần nghi ngờ tiền sản giật, tỉ số sFlt-1/PlGF là 12 (dưới ngưỡng 38) — khả năng không bị tiền sản giật trong 1 tuần tới là 99,3% theo Zeisler 2016, vì vậy có thể theo dõi ngoại trú thay vì nhập viện vội.

&emsp;Ví dụ ngược: cùng thai phụ đó, tỉ số là 120 (trên ngưỡng 38) — khả năng bị tiền sản giật trong 4 tuần tới là 36,7%, không phải 100%, vì vậy vẫn cần theo dõi sát và đánh giá lại, không được kết luận chắc chắn đã bị bệnh chỉ dựa vào 1 con số.

### 2.4. Chuỗi 3: Rối loạn chức năng nội mô toàn thân — từ nhau tới huyết áp, thận, gan, não

&emsp;**Tầng 1 — Cơ chế phân tử:** Nội mô tổn thương làm mất cân bằng giữa chất co mạch thromboxane A2 (TXA2) do tiểu cầu tiết ra và chất giãn mạch prostacyclin (PGI2) do nội mô tiết ra, nghiêng về phía TXA2.

&emsp;Đồng thời, nội mô tổn thương bộc lộ yếu tố von Willebrand và yếu tố mô (tissue factor), kích hoạt đông máu tại chỗ và tiêu thụ tiểu cầu cùng yếu tố đông máu.

&emsp;**Tầng 2 — Tổn thương từng cơ quan:** Ở thận, nội mô cầu thận sưng phồng (glomerular endotheliosis) làm hẹp lòng mao mạch cầu thận, mức lọc cầu thận giảm, creatinine tăng, protein thoát ra nước tiểu.

&emsp;Ở gan, co thắt mạch và thiếu máu gây hoại tử tế bào gan quanh tĩnh mạch trung tâm, men gan tăng, bao gan căng gây đau hạ sườn phải.

&emsp;Ở não, co thắt mạch não và phù não gây đau đầu, rối loạn thị giác, tăng phản xạ, co giật khi nặng, và ở phổi, tăng tính thấm mao mạch phổi gây phù phổi.

&emsp;**Tầng 3 — Biến đổi lâm sàng và xét nghiệm:** Thai phụ biểu hiện tăng huyết áp, phù mặt và tay chân tăng nhanh, tăng cân đột ngột, đau đầu, nhìn mờ, đau hạ sườn phải, nôn, tiểu ít.

&emsp;Xét nghiệm cho thấy creatinine tăng, men gan tăng, tiểu cầu giảm, LDH tăng do tan huyết, acid uric tăng do giảm thải qua thận.

&emsp;**Tầng 4 — Vì sao phải nhập viện khi có dấu hiệu nặng:** Rối loạn nội mô toàn thân không tự khỏi khi còn nhau thai, và có thể tiến triển từ nhẹ sang nặng trong vài giờ, vì vậy thai phụ có dấu hiệu nặng cần theo dõi nội trú với monitoring liên tục, không thể hẹn tái khám ngoại trú.

&emsp;**Tầng 5 — Phản chứng và hậu quả nếu điều trị sai hướng:** Hạ huyết áp đơn thuần mà không giải quyết nhau thai thì không chữa được bệnh: huyết áp có thể hạ tạm thời bằng thuốc, nhưng nội mô vẫn tổn thương và bệnh vẫn tiến triển, vì vậy điều trị dứt điểm duy nhất là sinh, còn thuốc chỉ mua thời gian an toàn để sinh.

```text
Nội mô tổn thương toàn thân
  → TXA2 tăng, PGI2 giảm → mạch co thắt → tăng huyết áp
  → Cầu thận sưng phồng → protein niệu + creatinine tăng
  → Gan thiếu máu → men gan tăng + đau hạ sườn phải
  → Não phù + co thắt mạch → đau đầu, nhìn mờ, co giật
  → Phổi tăng tính thấm → phù phổi
```

```text
1 cơ chế gốc (nội mô tổn thương)
  → 5 cơ quan đích cùng lúc (mạch, thận, gan, não, phổi)
  → 1 bệnh, nhiều biểu hiện: vì vậy tiền sản giật là bệnh đa hệ thống
  → Điều trị phải đa hệ thống, không chỉ hạ huyết áp
```

### 2.5. Chuỗi 4: Cơ chế aspirin — vì sao aspirin chỉ hiệu quả khi dùng sớm

&emsp;**Tầng 1 — Cơ chế phân tử:** Aspirin liều thấp ức chế không hồi phục enzyme cyclooxygenase-1 (COX-1) trong tiểu cầu, làm giảm tổng hợp thromboxane A2 (TXA2) vốn gây co mạch và kết tụ tiểu cầu.

&emsp;Ở liều 150 mg, aspirin ức chế TXA2 mạnh hơn nhiều so với liều 81 mg, trong khi tác dụng lên prostacyclin (PGI2) của nội mô ít hơn, vì vậy cán cân TXA2/PGI2 nghiêng về phía giãn mạch và chống kết tụ tiểu cầu.

&emsp;**Tầng 2 — Tác động lên tế bào và sinh lý bệnh:** Giảm TXA2 làm giảm kết tụ tiểu cầu trong lòng động mạch xoắn, cải thiện vi tuần hoàn nhau, và tạo điều kiện cho tế bào nuôi xâm nhập sâu hơn trong giai đoạn tái cấu trúc.

&emsp;Bằng chứng trực tiếp: trong thử nghiệm ASPRE, aspirin 150 mg làm giảm chỉ số xung động mạch tử cung (UtA-PI) rõ rệt, đặc biệt trước 20 tuần, trong khi huyết áp động mạch trung bình (MAP) không thay đổi theo Rolnik 2023 [DATA VERIFIED].

&emsp;**Tầng 3 — Biến đổi lâm sàng và xét nghiệm:** UtA-PI giảm nghĩa là sức cản động mạch tử cung giảm, máu tới nhau tốt hơn, nhau bớt thiếu máu, vì vậy sFlt-1 tăng ít hơn và bệnh khởi phát muộn hơn hoặc không khởi phát.

&emsp;Đáng chú ý, aspirin KHÔNG làm thay đổi quỹ đạo PlGF và PAPP-A trong thai kỳ theo Rolnik 2024 [DATA VERIFIED], nghĩa là aspirin không sửa dấu ấn sinh học mà sửa dòng máu nhau.

&emsp;**Tầng 4 — Vì sao chọn liều 150 mg và bắt đầu 11–14 tuần:** Phân tích gộp Roberge 2017 cho thấy aspirin bắt đầu từ 16 tuần trở xuống có hiệu quả giảm tiền sản giật theo liều (liều càng cao càng giảm), còn bắt đầu sau 16 tuần thì không còn quan hệ liều–đáp ứng và hiệu quả giảm hẳn [DATA VERIFIED].

&emsp;Phân tích gộp Roberge 2018 khẳng định thêm: aspirin chỉ giảm tiền sản giật sinh non, không giảm tiền sản giật đủ tháng, và chỉ khi bắt đầu từ 16 tuần trở xuống với liều từ 100 mg trở lên [DATA VERIFIED].

&emsp;**Tầng 5 — Phản chứng và hậu quả nếu dùng sai:** Nếu cho aspirin 81 mg sau 16 tuần cho thai phụ nguy cơ cao thì gần như không dự phòng được gì, nhưng thai phụ và bác sĩ lại tưởng đã được bảo vệ, dẫn tới chủ quan và bỏ lỡ theo dõi sát.

```text
Aspirin 150 mg, bắt đầu 11–14 tuần
  → Ức chế COX-1 tiểu cầu → TXA2 giảm, PGI2 tương đối tăng
  → Giảm kết tụ tiểu cầu trong động mạch xoắn
  → UtA-PI giảm (rõ nhất trước 20 tuần)
  → Máu tới nhau tốt hơn → nhau bớt thiếu máu
  → Tiền sản giật sinh non giảm 62%
```

```text
Aspirin bắt đầu sau 16 tuần
  → Động mạch xoắn đã tái cấu trúc xong hoặc đã hỏng xong
  → UtA-PI không còn cải thiện được
  → Không giảm tiền sản giật sinh non
  → Kết luận: cửa sổ can thiệp đóng lại ở 16 tuần
```

&emsp;Ví dụ: thai phụ nguy cơ cao được sàng lọc lúc 12 tuần, bắt đầu aspirin 150 mg mỗi đêm ngay hôm đó — đây là dùng đúng cửa sổ, vì tế bào nuôi vẫn đang xâm nhập và động mạch xoắn vẫn đang tái cấu trúc.

&emsp;Ví dụ ngược: thai phụ 24 tuần mới tới khám lần đầu, chưa từng sàng lọc, được cho aspirin 150 mg — lúc này aspirin gần như không còn tác dụng dự phòng tiền sản giật sinh non, việc cần làm là theo dõi sát và phát hiện sớm thay vì trông chờ vào aspirin.

### 2.6. Chuỗi 5: Từ tiền sản giật tới biến chứng mẹ–thai và bệnh tim mạch lâu dài

&emsp;**Tầng 1 — Cơ chế cấp tính:** Nhau thiếu máu nặng gây bong nhau non (abruption), thai chậm tăng trưởng nặng, suy thai cấp, và thai chết lưu khi máu tới nhau không còn đủ nuôi thai.

&emsp;**Tầng 2 — Biến chứng mẹ cấp tính:** Nội mô tổn thương toàn thân tiến triển thành sản giật co giật, hội chứng HELLP, phù phổi, suy thận cấp, xuất huyết não và đông máu rải rác trong lòng mạch.

&emsp;**Tầng 3 — Biến chứng thai cấp tính:** Sinh non do phải sinh sớm để cứu mẹ gây ra suy hô hấp sơ sinh, xuất huyết não thất, loạn sản phế quản phổi, nhiễm trùng sơ sinh và tử vong chu sinh.

&emsp;**Tầng 4 — Hậu quả lâu dài cho mẹ:** Phân tích gộp Wu 2017 trên hơn 6.400.000 thai phụ cho thấy tiền sản giật làm tăng nguy cơ suy tim trong tương lai gấp 4,19 lần, bệnh mạch vành gấp 2,50 lần, tử vong tim mạch gấp 2,21 lần và đột quỵ gấp 1,81 lần [DATA VERIFIED].

&emsp;**Tầng 5 — Hậu quả lâu dài cho con và ý nghĩa dự phòng:** Trẻ sinh ra từ thai kỳ tiền sản giật có nguy cơ cao hơn về kháng insulin, đái tháo đường type 2, bệnh mạch vành và tăng huyết áp khi trưởng thành theo FIGO 2019 [ABSTRACT VERIFIED].

&emsp;Vì vậy dự phòng tiền sản giật sinh non không chỉ cứu 1 thai kỳ mà còn giảm gánh nặng bệnh tim mạch cho cả 2 thế hệ, và đây là lý do FIGO 2019 coi sàng lọc tiền sản giật là ưu tiên sức khỏe cộng đồng toàn cầu [ABSTRACT VERIFIED].

```text
Tiền sản giật không điều trị
  → Mẹ: sản giật, HELLP, phù phổi, suy thận, xuất huyết não
  → Thai: bong nhau, suy thai, chết lưu, sinh non
  → Sơ sinh: suy hô hấp, xuất huyết não thất, tử vong chu sinh
  → Lâu dài: mẹ tăng nguy cơ tim mạch, con tăng nguy cơ chuyển hóa
```

```text
Tiền sản giật (thai kỳ)
  → Nội mô tổn thương kéo dài sau sinh
  → Tăng huyết áp mạn, kháng insulin, rối loạn mỡ máu
  → Suy tim, bệnh mạch vành, đột quỵ, tử vong tim mạch
  → Con: kháng insulin, đái tháo đường type 2, bệnh mạch vành
```

### 2.7. Diễn biến tự nhiên & Biến chứng

&emsp;Diễn biến tự nhiên của tiền sản giật chia làm 3 giai đoạn: giai đoạn âm thầm ở quý 1 (nhau bệnh, mẹ khỏe), giai đoạn tiền lâm sàng ở quý 2 (dấu ấn sinh học bất thường, huyết áp bắt đầu tăng), giai đoạn lâm sàng sau 20 tuần (tăng huyết áp kèm tổn thương cơ quan).

&emsp;Không có cách nào dự đoán chính xác 1 thai phụ cụ thể sẽ tiến triển nhanh hay chậm, vì vậy mọi thai phụ nguy cơ cao đều cần theo dõi sát sau khi sàng lọc, không được dựa vào cảm giác khỏe mạnh của thai phụ để kết luận an toàn.

| Giai đoạn | Thời gian điển hình | Đặc điểm lâm sàng | Yếu tố thúc đẩy chuyển giai đoạn |
|---|---|---|---|
| Âm thầm | 8–18 tuần | Mẹ hoàn toàn khỏe, chỉ PlGF giảm và UtA-PI tăng | Xâm nhập tế bào nuôi nông |
| Tiền lâm sàng | 19–24 tuần | Huyết áp bắt đầu tăng, sFlt-1 tăng | Nhau thiếu máu nặng dần |
| Lâm sàng | Sau 20 tuần | Tăng huyết áp kèm tổn thương cơ quan | Rối loạn nội mô toàn thân |
| Sau sinh | 48 giờ – 6 tuần sau sinh | Huyết áp có thể tăng vọt, sản giật sau sinh | Nội mô chưa hồi phục hoàn toàn |

&emsp;Biến chứng không xuất hiện ngẫu nhiên: mỗi biến chứng là hậu quả trực tiếp của 1 cơ chế bệnh sinh chưa được kiểm soát, và giải thích rõ chuỗi nhân quả này giúp người học nhớ biến chứng thay vì học vẹt danh sách.

- **Sản giật:**
  - *Cơ chế hình thành:* Co thắt mạch não và phù não do nội mô tổn thương, kèm tăng tính kích thích thần kinh.
  - *Thời điểm xuất hiện:* Thường sau 20 tuần, có thể xuất hiện trong chuyển dạ hoặc sau sinh.
  - *Dấu hiệu nhận biết sớm:* Đau đầu nặng không đáp ứng thuốc, nhìn mờ, tăng phản xạ, clonus.
  - *Phòng ngừa:* Magnesium sulfate cho thai phụ tiền sản giật nặng, và sinh kịp thời.
- **Hội chứng HELLP:**
  - *Cơ chế hình thành:* Tan huyết do hồng cầu vỡ khi đi qua mạch tổn thương, hoại tử gan do thiếu máu, tiêu thụ tiểu cầu do đông máu tại chỗ.
  - *Thời điểm xuất hiện:* Thường quý 3, có thể xuất hiện sau sinh.
  - *Dấu hiệu nhận biết sớm:* Đau hạ sườn phải dữ dội, buồn nôn, men gan tăng, tiểu cầu giảm.
  - *Phòng ngừa:* Phát hiện sớm qua xét nghiệm định kỳ ở thai phụ nguy cơ cao, sinh kịp thời.
- **Bong nhau non:**
  - *Cơ chế hình thành:* Động mạch xoắn co thắt và vỡ gây chảy máu sau nhau, tách nhau khỏi thành tử cung.
  - *Thời điểm xuất hiện:* Quý 3, thường đột ngột với đau bụng dữ dội và ra máu.
  - *Dấu hiệu nhận biết sớm:* Đau bụng liên tục, tử cung co cứng, tim thai bất thường.
  - *Phòng ngừa:* Kiểm soát huyết áp, theo dõi sát thai phụ tiền sản giật nặng.
- **Phù phổi:**
  - *Cơ chế hình thành:* Tăng tính thấm mao mạch phổi kèm tăng áp lực thủy tĩnh do tăng huyết áp và truyền dịch quá nhiều.
  - *Thời điểm xuất hiện:* Quý 3 hoặc sau sinh, thường đột ngột với khó thở.
  - *Dấu hiệu nhận biết sớm:* Khó thở khi nằm, thở nhanh, SpO2 giảm, nghe phổi có ran ẩm.
  - *Phòng ngừa:* Hạn chế truyền dịch, theo dõi SpO2 và lượng nước tiểu, hạ huyết áp kịp thời.

&emsp;**Yếu tố tiên lượng xấu:**
- Tiền sử tiền sản giật kèm sinh non trước 34 tuần, vì tái phát sớm và nặng hơn lần trước.
- Tăng huyết áp mạn kèm tiền sản giật chồng, vì aspirin kém hiệu quả và bệnh tiến triển nhanh hơn.
- PlGF rất thấp (dưới 0,712 MoM) theo Shen 2021, vì phản ánh nhau thiếu máu nặng và nguy cơ tiền sản giật sinh non dù đã dùng aspirin [DATA VERIFIED].
- Nguy cơ ước tính rất cao (1:2 tới 1:10) theo Shen 2021, vì nguy cơ tiền sản giật sinh non cao gấp 6,71 lần so với nhóm nguy cơ 1:51 tới 1:100 [DATA VERIFIED].

### 🛑 DỪNG 1 PHÚT — TỰ KIỂM TRA

> 1. Vì sao aspirin phải bắt đầu trước 16 tuần mới dự phòng được tiền sản giật sinh non?
> 2. Thai phụ nghi ngờ tiền sản giật có tỉ số sFlt-1/PlGF là 20 — kết luận được gì trong 1 tuần tới?
>
> *(Đáp án: 1. Vì aspirin tác động lên quá trình tái cấu trúc động mạch xoắn diễn ra từ 8 tới 18 tuần, bắt đầu sau 16 tuần thì cửa sổ tái cấu trúc đã đóng lại, UtA-PI không còn cải thiện được. 2. Tỉ số 20 nằm dưới ngưỡng 38, giá trị dự báo âm tính là 99,3% cho việc không bị tiền sản giật trong 1 tuần tới theo Zeisler 2016, vì vậy có thể theo dõi ngoại trú và đánh giá lại.)*

---

## 3. CHẨN ĐOÁN

### 3.1. Lâm sàng [CỐT LÕI]

&emsp;Triệu chứng cơ năng của tiền sản giật thường mơ hồ và dễ bị bỏ qua, vì vậy bác sĩ phải chủ động hỏi thay vì chờ thai phụ tự kể.

&emsp;Đau đầu mới xuất hiện, nặng, không đáp ứng paracetamol, là triệu chứng thần kinh hay gặp nhất và là dấu hiệu cảnh báo sớm của sản giật sắp xảy ra.

&emsp;Rối loạn thị giác gồm nhìn mờ, nhìn thấy đốm sáng nhấp nháy, nhìn đôi, hoặc mất thị trường tạm thời, phản ánh co thắt mạch não và phù não.

&emsp;Đau hạ sườn phải hoặc đau thượng vị dữ dội, dai dẳng, không liên quan bữa ăn, phản ánh gan thiếu máu và bao gan căng, và là triệu chứng hay bị nhầm với đau dạ dày hay trào ngược thai kỳ.

&emsp;Buồn nôn và nôn mới xuất hiện ở quý 3, sau khi thai nghén quý 1 đã hết từ lâu, cũng là dấu hiệu gan và hệ thần kinh trung ương bị ảnh hưởng.

&emsp;Khó thở, đặc biệt khó thở khi nằm, là dấu hiệu phù phổi sớm và cần đánh giá ngay, không được hẹn tái khám.

&emsp;Tăng cân đột ngột (hơn 2 kg trong 1 tuần) và phù mặt, phù tay xuất hiện nhanh, phản ánh giữ nước do tăng tính thấm mao mạch và giảm protein máu.

&emsp;Tiểu ít (dưới 500 mL trong 24 giờ) là dấu hiệu suy thận tiến triển và là chỉ định nhập viện khẩn.

&emsp;Dấu hiệu thực thể quan trọng nhất là huyết áp đo đúng kỹ thuật: thai phụ ngồi nghỉ 5 phút, lưng tựa, chân không bắt chéo, cánh tay đặt ngang mức tim, dùng cỡ bao đo phù hợp với chu vi cánh tay.

&emsp;Phản xạ gân xương tăng (tăng phản xạ gối) và clonus (co giật nhịp nhàng khi gấp mu bàn chân đột ngột) là dấu hiệu tăng kích thích thần kinh, cảnh báo sản giật.

&emsp;Khám bụng thấy tử cung co cứng liên tục hoặc đau bụng dữ dội gợi ý bong nhau non, cần đánh giá tim thai ngay.

&emsp;Ví dụ: thai phụ 33 tuần tới khám vì đau đầu 2 ngày không đỡ bằng paracetamol, huyết áp 155/105 mmHg, nhìn mờ — đây là ca nghi ngờ tiền sản giật nặng, cần làm xét nghiệm ngay và nhập viện, không được cho về nhà uống thuốc giảm đau.

&emsp;Ví dụ: thai phụ 29 tuần, phù chân nhẹ buổi tối, huyết áp 118/76 mmHg, không đau đầu, không nhìn mờ — đây là phù sinh lý thai kỳ, cần dặn theo dõi và tái khám định kỳ, không phải tiền sản giật.

> ⚠️ HỌC VIÊN HAY NHẦM: Phù chân đơn thuần ở quý 3 rất hay gặp ở thai kỳ bình thường và KHÔNG phải tiêu chí chẩn đoán tiền sản giật. Tiền sản giật cần tăng huyết áp kèm tổn thương cơ quan, phù chỉ là triệu chứng gợi ý, không phải tiêu chí.

### 3.2. Cận lâm sàng [CỐT LÕI]

> 🚨 **BOX ĐỎ — AN TOÀN TRƯỚC KHI CHẨN ĐOÁN THƯỜNG QUY:** Thai phụ sau 20 tuần có huyết áp ≥160/110 mmHg, hoặc đau đầu nặng không đáp ứng thuốc, hoặc nhìn mờ, hoặc đau hạ sườn phải dữ dội, hoặc co giật, hoặc khó thở → nguy cơ đang bỏ sót là tiền sản giật nặng, sản giật hoặc phù phổi → hành động ngay là đo lại huyết áp sau vài phút, làm xét nghiệm máu và nước tiểu khẩn, cho magnesium sulfate nếu có chỉ định, hạ huyết áp nặng trong 30–60 phút, và chuyển ngay tới khoa sản có hồi sức tích cực, không được để thai phụ chờ khám ngoại trú.

&emsp;**Đo huyết áp và tính MAP:** Đo huyết áp 2 lần cách nhau ít nhất 4 giờ để chẩn đoán, trừ huyết áp nặng ≥160/110 mmHg thì đo lại sau vài phút theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;MAP tính bằng công thức ở mục 0.1, và MAP tăng sớm là dấu hiệu nhạy nhất trong các chỉ số huyết áp để dự báo tiền sản giật.

&emsp;**Xét nghiệm máu bắt buộc khi nghi ngờ tiền sản giật:** Công thức máu (đánh giá tiểu cầu và hematocrit), men gan AST và ALT, LDH, creatinine máu, acid uric (tùy chọn, hỗ trợ nhưng không quyết định chẩn đoán).

&emsp;Tiểu cầu giảm, men gan tăng, LDH tăng và creatinine tăng là 4 trụ cột xét nghiệm của tiền sản giật, và theo dõi xu hướng thay đổi của chúng quan trọng hơn 1 giá trị đơn lẻ.

&emsp;**Xét nghiệm nước tiểu:** Tỉ số protein/creatinine niệu là xét nghiệm chuẩn để xác định protein niệu, thay thế dần việc gom nước tiểu 24 giờ vì nhanh hơn và chính xác tương đương.

&emsp;Que thử nước tiểu (dipstick) ≥2+ chỉ dùng khi không làm được tỉ số protein/creatinine, vì que thử dễ dương tính giả khi nước tiểu loãng hay nhiễm trùng tiểu.

&emsp;**Xét nghiệm PlGF và tỉ số sFlt-1/PlGF:** PlGF máu mẹ đo bằng máy xét nghiệm miễn dịch tự động, kết quả trả trong vài giờ, dùng để hỗ trợ chẩn đoán và tiên lượng ở thai phụ nghi ngờ tiền sản giật từ 20 tuần tới 36 tuần 6 ngày theo NICE 2019 [GUIDELINE VERIFIED].

&emsp;Tỉ số sFlt-1/PlGF ≤38 loại trừ tiền sản giật trong 1 tuần tới với giá trị dự báo âm tính 99,3%, độ nhạy 80,0% và độ đặc hiệu 78,3% theo Zeisler 2016 [DATA VERIFIED].

&emsp;Tỉ số sFlt-1/PlGF >38 dự báo tiền sản giật trong 4 tuần tới với giá trị dự báo dương tính 36,7%, độ nhạy 66,2% và độ đặc hiệu 83,1% theo Zeisler 2016 [DATA VERIFIED].

&emsp;Tỉ số sFlt-1/PlGF còn phân biệt được tiền sản giật với tăng huyết áp thai kỳ và tăng huyết áp mạn, vì tỉ số ở tiền sản giật cao hơn hẳn 2 thể kia theo Verlohren 2012 [ABSTRACT VERIFIED].

&emsp;Thử nghiệm PARROT cho thấy khi bác sĩ biết kết quả PlGF và dùng kèm thuật toán xử trí, thời gian tới chẩn đoán tiền sản giật rút từ 4,1 ngày xuống 1,9 ngày, và biến cố nặng ở mẹ giảm từ 5% xuống 4% theo Duhig 2019 [DATA VERIFIED].

&emsp;**Siêu âm Doppler động mạch tử cung (UtA-PI):** Đo ở 11–13 tuần 6 ngày cùng lúc với siêu âm đo độ mờ da gáy, bằng mặt cắt dọc tử cung, xác định động mạch tử cung ở ngang mức lỗ trong cổ tử cung, góc siêu âm dưới 30 độ, lấy 3 sóng liên tiếp giống nhau theo FIGO 2019 [ABSTRACT VERIFIED].

&emsp;UtA-PI trung bình của 2 bên càng cao thì sức cản càng lớn, và giá trị này được chuyển thành bội số trung vị (multiple of the median, viết tắt MoM) sau khi hiệu chỉnh theo tuổi thai và đặc điểm mẹ.

&emsp;**Siêu âm thai và Doppler động mạch rốn:** Đánh giá tăng trưởng thai, lượng nước ối và dòng máu rốn để phát hiện thai chậm tăng trưởng, là 1 trong các tiêu chí rối loạn chức năng nhau thai–tử cung của ISSHP 2018.

&emsp;**Theo dõi tim thai:** Monitoring tim thai không co thắt (non-stress test) và trắc đồ sinh lý thai (biophysical profile) giúp đánh giá tình trạng thai khi mẹ bị tiền sản giật và quyết định thời điểm sinh.

![Sơ đồ xương cá (fishbone) các xét nghiệm máu trong tiền sản giật: LDH và acid uric ở phía trên, AST/ALT và tiểu cầu (Plt) cùng creatinine (Cr) ở phía dưới. Đây là bộ xét nghiệm cần nhớ khi đánh giá mức độ nặng: men gan và LDH tăng phản ánh tổn thương gan và tan huyết, tiểu cầu giảm phản ánh tiêu thụ tiểu cầu, creatinine tăng phản ánh suy thận, acid uric tăng phản ánh giảm thải qua thận. Nguồn: Zacharychasehamilton, Wikimedia Commons. Giấy phép: CC BY-SA 4.0.](images/03_fishbone_co_che.png)

&emsp;Hình xương cá trên là mẹo nhớ bộ xét nghiệm máu của tiền sản giật: 2 nhánh trên là LDH và acid uric, 2 nhánh dưới là men gan với tiểu cầu và creatinine.

&emsp;Khi đọc kết quả, đừng đọc từng chỉ số riêng lẻ mà đọc theo cụm: men gan tăng kèm tiểu cầu giảm là HELLP, creatinine tăng kèm tiểu ít là suy thận, LDH tăng kèm thiếu máu là tan huyết.

&emsp;Ví dụ: thai phụ 35 tuần, huyết áp 150/100 mmHg, AST 95 IU/L, tiểu cầu 110.000/microL, creatinine 1,0 mg/dL, LDH 650 IU/L — bộ xét nghiệm này cho thấy gan, máu và thận đều đã tổn thương, đủ tiêu chí tiền sản giật nặng dù huyết áp chưa tới 160/110 mmHg.

### 3.3. Chẩn đoán phân biệt

| Bệnh | Giống | Khác — điểm quyết định |
|---|---|---|
| Tăng huyết áp thai kỳ | Tăng huyết áp sau 20 tuần | Không có protein niệu hay tổn thương cơ quan |
| Tăng huyết áp mạn | Huyết áp ≥140/90 mmHg | Có từ trước thai hoặc trước 20 tuần |
| Bệnh thận mạn | Protein niệu, creatinine tăng | Có từ trước thai, không có tăng huyết áp mới |
| Viêm gan cấp thai kỳ | Men gan tăng, đau hạ sườn phải | Không tăng huyết áp, không giảm tiểu cầu |
| Hội chứng HELLP | Men gan tăng, tiểu cầu giảm | Là biến thể nặng của tiền sản giật, không phải bệnh riêng |
| Gan nhiễm mỡ cấp thai kỳ | Men gan tăng, đau bụng, nôn | Hạ đường huyết, rối loạn đông máu nặng, không tăng huyết áp |

> ⚠️ HỌC VIÊN HAY NHẦM: Gan nhiễm mỡ cấp thai kỳ và HELLP rất dễ nhầm vì cùng đau bụng, nôn và men gan tăng. Điểm quyết định là gan nhiễm mỡ cấp thường có hạ đường huyết và rối loạn đông máu nặng mà không tăng huyết áp, còn HELLP luôn đi kèm tăng huyết áp và giảm tiểu cầu rõ rệt.

### 🛑 DỪNG 1 PHÚT — TỰ KIỂM TRA

> 1. Thai phụ 31 tuần, huyết áp 148/96 mmHg, protein niệu âm tính, men gan bình thường, tiểu cầu 210.000/microL — chẩn đoán nào phù hợp nhất lúc này?
> 2. Tỉ số sFlt-1/PlGF >38 có nghĩa là chắc chắn thai phụ đã bị tiền sản giật không?
>
> *(Đáp án: 1. Tăng huyết áp thai kỳ, vì có tăng huyết áp mới sau 20 tuần nhưng chưa có protein niệu hay tổn thương cơ quan nào, cần theo dõi sát vì có thể tiến triển thành tiền sản giật. 2. Không, tỉ số >38 chỉ dự báo tiền sản giật trong 4 tuần tới với giá trị dự báo dương tính 36,7% theo Zeisler 2016, vẫn cần theo dõi và đánh giá lại lâm sàng.)*

---

## 4. EVIDENCE & GUIDELINES

### 4.1. So sánh các phương pháp sàng lọc quý 1 [CỐT LÕI]

&emsp;Bảng dưới đây là bảng so sánh duy nhất của bài về hiệu quả sàng lọc, mọi con số tỉ lệ phát hiện trong bài đều lấy từ bảng này và từ phân tích gộp Chaemsaithong 2022 cùng thử nghiệm ASPRE.

| Phương pháp sàng lọc | Tỉ lệ phát hiện (sinh non / đủ tháng) | Tỉ lệ dương tính giả |
|---|---|---|
| ACOG 2013 (chỉ yếu tố mẹ) | 5% / 2% | 0,2% |
| NICE 2019 (chỉ yếu tố mẹ) | 41% / 34% | 10% |
| FMF triple test (yếu tố mẹ + MAP + PlGF + UtA-PI) | 75% / 43% | 10% |

&emsp;Bảng cho thấy sàng lọc chỉ bằng yếu tố mẹ của ACOG 2013 bỏ sót tới 95% số ca tiền sản giật sinh non, trong khi FMF triple test phát hiện được 75% số ca với cùng mức dương tính giả 10% như NICE theo Chaemsaithong 2022 [DATA VERIFIED].

&emsp;Tỉ lệ phát hiện 75% của FMF trong bảng là con số cho tiền sản giật sinh non; với tiền sản giật khởi phát sớm (sinh trước 34 tuần), tỉ lệ phát hiện của FMF lên tới 90% theo Chaemsaithong 2022 [DATA VERIFIED].

### 4.2. Các bằng chứng quyết định — mỗi mục kết bằng cách dạy

&emsp;**FIGO 2019 (Poon và cộng sự):** Khuyến cáo sàng lọc phổ cập tiền sản giật sinh non cho mọi thai phụ bằng xét nghiệm kết hợp quý 1, ngưỡng nguy cơ cao là ≥1:100, aspirin khoảng 150 mg mỗi đêm từ 11–14 tuần 6 ngày tới 36 tuần [ABSTRACT VERIFIED].
Dạy thế nào: Sàng lọc cho tất cả, không chỉ nhóm có vẻ nguy cơ, vì hơn 1 nửa số ca tiền sản giật xảy ra ở thai phụ không có yếu tố nguy cơ rõ rệt.

&emsp;**ACOG 2020, Practice Bulletin 222:** Định nghĩa tiền sản giật và tiền sản giật nặng, khuyến cáo aspirin 81 mg mỗi ngày cho thai phụ nguy cơ cao, bắt đầu 12–28 tuần và tốt nhất trước 16 tuần, dùng tới lúc sinh [GUIDELINE VERIFIED].
Dạy thế nào: Dùng ACOG để chẩn đoán và xử trí khi đã bị bệnh, dùng FIGO để sàng lọc và dự phòng, vì 2 tài liệu bổ sung nhau chứ không mâu thuẫn.

&emsp;**NICE 2019, NG133:** Khuyến cáo aspirin 75–150 mg mỗi ngày từ 12 tuần tới lúc sinh cho thai phụ nguy cơ cao, mục tiêu huyết áp 135/85 mmHg ở tăng huyết áp mạn, và xét nghiệm PlGF để loại trừ tiền sản giật từ 20 tuần tới 36 tuần 6 ngày [GUIDELINE VERIFIED].
Dạy thế nào: NICE là cầu nối thực hành cho hệ thống thiếu nguồn lực, vì liều aspirin 75–150 mg linh hoạt theo thuốc sẵn có tại địa phương.

&emsp;**USPSTF 2021 (Henderson và cộng sự):** Khuyến cáo mức B dùng aspirin 81 mg mỗi ngày sau 12 tuần thai cho thai phụ nguy cơ cao, vì lợi ích ròng đáng kể trong việc giảm tiền sản giật, sinh non, thai nhỏ và tử vong chu sinh [ABSTRACT VERIFIED].
Dạy thế nào: USPSTF là cơ sở để tư vấn thai phụ rằng aspirin dự phòng có lợi ích đã được chứng minh, không phải thuốc thử nghiệm.

&emsp;**ISSHP 2018 (Brown và cộng sự):** Phân loại tăng huyết áp thai kỳ thành 4 thể và định nghĩa tiền sản giật không bắt buộc protein niệu, chấp nhận tổn thương cơ quan khác làm tiêu chí [GUIDELINE VERIFIED].
Dạy thế nào: Dạy định nghĩa ISSHP 2018 làm chuẩn chẩn đoán, vì đây là định nghĩa được FIGO 2019 và nhiều guideline quốc tế dẫn lại.

&emsp;**ASPRE 2017 (Rolnik và cộng sự):** Thử nghiệm ngẫu nhiên, mù đôi, 1.776 thai phụ nguy cơ cao, aspirin 150 mg mỗi đêm từ 11–14 tuần tới 36 tuần làm giảm tiền sản giật sinh non từ 4,3% xuống 1,6%, OR 0,38, p = 0,004, tuân thủ ≥85% liều ở 79,9% thai phụ [DATA VERIFIED].
Dạy thế nào: Đây là bằng chứng nền tảng cho mọi khuyến cáo aspirin 150 mg, dạy kèm cả liều, thời điểm bắt đầu, thời điểm dừng và tỉ lệ tuân thủ.

&emsp;**ASPRE screening 2017 (Rolnik và cộng sự):** Sàng lọc 25.797 thai phụ bằng thuật toán FMF ở 11–13 tuần, tỉ lệ phát hiện tiền sản giật sinh non là 76,7% và đủ tháng là 43,1% ở ngưỡng 1:100, với tỉ lệ dương tính giả 9,2% [DATA VERIFIED].
Dạy thế nào: Dạy con số 76,7% làm chuẩn hiệu quả sàng lọc thực tế, vì đây là hiệu quả đo được trong chính thử nghiệm ASPRE chứ không phải mô hình lý thuyết.

&emsp;**O'Gorman 2016:** Mô hình nguy cơ cạnh tranh (competing risks model) kết hợp yếu tố mẹ với MAP, UtA-PI và PlGF dự báo 75% tiền sản giật sinh non và 47% tiền sản giật đủ tháng ở tỉ lệ dương tính giả 10%, vượt xa sàng lọc chỉ bằng yếu tố mẹ (49% và 38%) [DATA VERIFIED].
Dạy thế nào: Dạy mô hình này để giải thích vì sao thuật toán FMF không phải là cộng điểm yếu tố nguy cơ mà là tính xác suất cá thể hóa theo từng thai phụ.

&emsp;**Chaemsaithong 2022:** Tổng quan so sánh cho thấy sàng lọc bằng yếu tố mẹ của ACOG 2013 chỉ phát hiện 5% tiền sản giật sinh non, NICE phát hiện 41%, FMF triple test phát hiện 90% khởi phát sớm và 75% sinh non, và số thai phụ cần sàng lọc để phòng 1 ca tiền sản giật sinh non là 250 [DATA VERIFIED].
Dạy thế nào: Dạy bảng so sánh ở mục 4.1 thay vì dạy từng con số rời rạc, vì quyết định chọn phương pháp sàng lọc cần nhìn toàn bộ bảng cùng lúc.

&emsp;**Roberge 2017:** Phân tích gộp 45 thử nghiệm với 20.909 thai phụ cho thấy aspirin bắt đầu từ 16 tuần trở xuống giảm tiền sản giật (RR 0,57), tiền sản giật nặng (RR 0,47) và thai chậm tăng trưởng (RR 0,56) theo quan hệ liều–đáp ứng, còn bắt đầu sau 16 tuần thì hiệu quả giảm hẳn và mất quan hệ liều–đáp ứng [DATA VERIFIED].
Dạy thế nào: Dạy mốc 16 tuần là ranh giới cứng, không phải khuyến cáo mềm, vì sau mốc này tăng liều cũng không cứu được hiệu quả.

&emsp;**Roberge 2018:** Phân tích gộp 16 thử nghiệm với 18.907 thai phụ cho thấy aspirin giảm tiền sản giật sinh non (RR 0,62) nhưng không giảm tiền sản giật đủ tháng (RR 0,92), và hiệu quả chỉ rõ khi bắt đầu từ 16 tuần trở xuống với liều từ 100 mg trở lên (RR 0,33) [DATA VERIFIED].
Dạy thế nào: Dạy rõ aspirin dự phòng tiền sản giật sinh non chứ không phải mọi tiền sản giật, để thai phụ đủ tháng vẫn được theo dõi dù đã uống aspirin đúng.

&emsp;**Wright 2017 (tuân thủ):** Phân tích phụ ASPRE cho thấy hiệu quả aspirin phụ thuộc tuân thủ: tiền sản giật sinh non xảy ra ở 0,9% thai phụ tuân thủ ≥90% số viên thuốc, so với 3,3% ở nhóm tuân thủ thấp hơn trong nhánh aspirin [DATA VERIFIED].
Dạy thế nào: Dạy tuân thủ là 1 phần của đơn thuốc, phải hỏi lại thai phụ có uống đều mỗi đêm không ở mỗi lần tái khám, không chỉ kê đơn rồi thôi.

&emsp;**Shen 2021 và Wright 2017 (nhóm nhỏ):** Thai phụ tăng huyết áp mạn gần như không được lợi từ aspirin: tiền sản giật sinh non xảy ra ở 10,2% nhóm aspirin so với 8,2% nhóm giả dược, trong khi nhóm không tăng huyết áp mạn là 1,1% so với 3,9%, và tương tác giữa aspirin với tăng huyết áp mạn có ý nghĩa thống kê (p = 0,042) [DATA VERIFIED].
Dạy thế nào: Thai phụ tăng huyết áp mạn dù uống aspirin vẫn phải theo dõi sát như chưa được dự phòng, vì aspirin có thể không đủ hiệu quả ở nhóm này.

&emsp;**Nicolaides 2024 (SPREE + ASPRE):** Phân tích kết hợp 16.451 thai phụ cho thấy FMF triple test phát hiện 82% số ca sinh non do tiền sản giật so với 39% của NICE, và aspirin dự phòng được 65% số ca sinh non do tiền sản giật, nhưng không giảm sinh non tự phát [DATA VERIFIED].
Dạy thế nào: Dạy aspirin giảm sinh non do phải sinh sớm vì tiền sản giật, không giảm sinh non tự phát, vì vậy đừng hứa với thai phụ rằng aspirin sẽ giữ thai đủ tháng trong mọi trường hợp.

&emsp;**Zeisler 2016 và Verlohren 2012:** Tỉ số sFlt-1/PlGF ≤38 loại trừ tiền sản giật trong 1 tuần với giá trị dự báo âm tính 99,3%, tỉ số >38 dự báo tiền sản giật trong 4 tuần với giá trị dự báo dương tính 36,7%, và tỉ số phân biệt được tiền sản giật với tăng huyết áp thai kỳ và tăng huyết áp mạn [DATA VERIFIED].
Dạy thế nào: Dạy tỉ số này là xét nghiệm loại trừ mạnh và khẳng định yếu, dùng để quyết định nhập viện hay theo dõi ngoại trú, không dùng để chẩn đoán 1 mình.

&emsp;**PARROT 2019 (Duhig và cộng sự):** Thử nghiệm 1.023 thai phụ nghi ngờ tiền sản giật cho thấy biết kết quả PlGF kèm thuật toán xử trí rút thời gian tới chẩn đoán từ 4,1 ngày xuống 1,9 ngày và giảm biến cố nặng ở mẹ từ 5% xuống 4% [DATA VERIFIED].
Dạy thế nào: Dạy PlGF không chỉ là con số xét nghiệm mà là công cụ rút ngắn thời gian quyết định, vì vậy kết quả phải được trả nhanh và gắn với hành động cụ thể.

&emsp;**Hofmeyr 2018 (Cochrane):** Tổng quan 27 nghiên cứu với 18.064 thai phụ cho thấy bổ sung canxi liều cao giảm tiền sản giật (RR 0,45), rõ nhất ở thai phụ ăn ít canxi (RR 0,36) và thai phụ nguy cơ cao (RR 0,22) [DATA VERIFIED].
Dạy thế nào: Dạy canxi là dự phòng cho thai phụ ăn ít canxi, không phải cho mọi thai phụ, và phải hỏi chế độ ăn trước khi kê.

&emsp;**CHAP 2022 (Tita và cộng sự):** Thử nghiệm 2.408 thai phụ tăng huyết áp mạn nhẹ cho thấy điều trị để huyết áp dưới 140/90 mmHg giảm biến cố gộp (tiền sản giật nặng, sinh non có chỉ định, bong nhau, tử vong thai) từ 37,0% xuống 30,2%, RR hiệu chỉnh 0,82, mà không tăng thai nhỏ so với tuổi thai [DATA VERIFIED].
Dạy thế nào: Dạy mốc điều trị tăng huyết áp mạn thai kỳ đã đổi từ 160/110 mmHg xuống 140/90 mmHg sau CHAP, và đừng ngừng thuốc hạ huyết áp khi thai phụ có thai.

&emsp;**Magpie 2002 (Altman và cộng sự):** Thử nghiệm 10.141 thai phụ tiền sản giật ở 33 quốc gia cho thấy magnesium sulfate giảm 58% nguy cơ sản giật (0,8% so với 1,9%) và có xu hướng giảm tử vong mẹ (RR 0,55), với tác dụng phụ gặp ở 24% so với 5% ở nhóm giả dược [DATA VERIFIED].
Dạy thế nào: Dạy magnesium sulfate là thuốc dự phòng và điều trị sản giật, không phải thuốc hạ huyết áp, và phải theo dõi phản xạ gân xương cùng lượng nước tiểu khi truyền.

&emsp;**Wu 2017:** Phân tích gộp 22 nghiên cứu với hơn 6.400.000 thai phụ cho thấy tiền sản giật làm tăng nguy cơ suy tim tương lai gấp 4,19 lần, bệnh mạch vành gấp 2,50 lần, tử vong tim mạch gấp 2,21 lần và đột quỵ gấp 1,81 lần [DATA VERIFIED].
Dạy thế nào: Dạy thai phụ sau tiền sản giật cần theo dõi huyết áp, đường huyết và mỡ máu suốt đời, vì thai kỳ đã bộc lộ nguy cơ tim mạch tương lai của họ.

---

## 5. ĐIỀU TRỊ, QUẢN LÝ VÀ THEO DÕI

### 5.1. Nguyên tắc chung

&emsp;Điều trị tiền sản giật chia làm 2 giai đoạn rõ rệt: dự phòng trước khi bệnh xuất hiện (quý 1) và xử trí sau khi bệnh đã chẩn đoán (sau 20 tuần).

&emsp;Giai đoạn dự phòng có mục tiêu duy nhất là ngăn tiền sản giật sinh non xảy ra, bằng cách sàng lọc quý 1 và cho aspirin đúng người, đúng liều, đúng thời điểm.

&emsp;Giai đoạn xử trí có mục tiêu khác hẳn: bảo vệ mẹ khỏi biến chứng nặng, bảo vệ thai khỏi sinh non quá sớm, và chọn thời điểm sinh cân bằng giữa 2 nguy cơ này.

&emsp;Không có thuốc nào chữa khỏi tiền sản giật khi còn nhau thai, vì vậy mọi điều trị sau chẩn đoán đều là điều trị hỗ trợ và mua thời gian, còn điều trị dứt điểm duy nhất là sinh và lấy nhau ra.

&emsp;Nguyên tắc an toàn xuyên suốt bài: thai phụ nguy cơ cao nhưng chưa có bệnh thì theo dõi sát và dự phòng, thai phụ đã có dấu hiệu nặng thì nhập viện và xử trí cấp cứu, không bao giờ để thai phụ nặng chờ khám ngoại trú.

### 5.2. Aspirin dự phòng — ai, liều nào, từ khi nào tới khi nào [CỐT LÕI]

&emsp;**Mục tiêu:** Ngăn tiền sản giật sinh non ở thai phụ nguy cơ cao bằng cách cải thiện tái cấu trúc động mạch xoắn trong cửa sổ 8–18 tuần.

&emsp;**Khi nào dùng:** Cho thai phụ nguy cơ cao tiền sản giật sinh non, xác định bằng sàng lọc quý 1 FMF (nguy cơ ≥1:100) hoặc bằng tiêu chí yếu tố nguy cơ của ACOG và NICE (1 yếu tố nguy cơ cao, hoặc từ 2 yếu tố nguy cơ trung bình trở lên).

&emsp;**Khi nào không dùng:** Không cho aspirin thường quy cho mọi thai phụ nguy cơ thấp theo FIGO 2019 [ABSTRACT VERIFIED].

&emsp;**Cần chuẩn bị gì:** Tuổi thai chính xác (siêu âm quý 1 đo chiều dài đầu–mông), kết quả sàng lọc quý 1 hoặc danh sách yếu tố nguy cơ, tiền sử dị ứng aspirin và thuốc chống viêm không steroid (NSAID), tiền sử loét dạ dày tá tràng và rối loạn đông máu.

&emsp;**Liều và cách dùng theo FIGO 2019:** Aspirin khoảng 150 mg uống 1 lần mỗi đêm, bắt đầu 11–14 tuần 6 ngày, dùng tới 36 tuần, hoặc tới lúc sinh, hoặc tới khi chẩn đoán tiền sản giật [ABSTRACT VERIFIED].

&emsp;**Liều và cách dùng theo ACOG 2020 và USPSTF 2021:** Aspirin 81 mg mỗi ngày, bắt đầu 12–28 tuần và tốt nhất trước 16 tuần, dùng tới lúc sinh [GUIDELINE VERIFIED].

&emsp;**Liều và cách dùng theo NICE 2019:** Aspirin 75–150 mg mỗi ngày từ 12 tuần tới lúc sinh [GUIDELINE VERIFIED].

&emsp;**Kết quả thay đổi quyết định ra sao:** Liều 150 mg có bằng chứng thử nghiệm ngẫu nhiên mạnh nhất (ASPRE), liều 81 mg có bằng chứng từ USPSTF và ACOG, liều 75–150 mg của NICE linh hoạt theo thuốc sẵn có tại địa phương.

&emsp;**Bẫy và an toàn:** Aspirin chống chỉ định khi dị ứng aspirin hoặc NSAID, loét dạ dày tá tràng đang hoạt động, hen nặng do aspirin, rối loạn đông máu nặng, bệnh gan giai đoạn cuối.

&emsp;**Tuân thủ:** Hiệu quả aspirin phụ thuộc tuân thủ: thai phụ uống ≥90% số viên thuốc có tỉ lệ tiền sản giật sinh non 0,9%, so với 3,3% ở nhóm tuân thủ thấp hơn trong nhánh aspirin theo Wright 2017 [DATA VERIFIED].

&emsp;**An toàn về cân nặng lúc sinh:** Aspirin làm dịch chuyển phân bố cân nặng lúc sinh từ dưới 2.500 g lên 2.500–4.000 g mà không tăng tỉ lệ trẻ lớn so với tuổi thai (5,5% so với 6,2%, p = 0,667) theo Rolnik 2025, đã đối chiếu toàn văn [FULL TEXT VERIFIED].

&emsp;**Ngoại lệ cần thận trọng:** Ở thai phụ đái tháo đường từ trước, aspirin có thể liên quan tăng tỉ lệ trẻ lớn so với tuổi thai, vì vậy nhóm này cần theo dõi tăng trưởng thai sát hơn theo Rolnik 2025 [FULL TEXT VERIFIED].

&emsp;**Khi nào chuyển tuyến:** Thai phụ nguy cơ rất cao (nguy cơ ước tính 1:2 tới 1:10) hoặc PlGF dưới 0,712 MoM cần chuyển tới cơ sở sản khoa tuyến trên để theo dõi sát, vì aspirin có thể không đủ hiệu quả theo Shen 2021 [DATA VERIFIED].

&emsp;Ví dụ: thai phụ 12 tuần, sàng lọc FMF nguy cơ 1:45, không dị ứng aspirin — bắt đầu aspirin 150 mg mỗi đêm ngay hôm đó, dặn uống vào buổi tối sau ăn, tái khám 4 tuần sau để kiểm tra tuân thủ và huyết áp.

&emsp;Ví dụ: thai phụ 12 tuần, sàng lọc FMF nguy cơ 1:800, không yếu tố nguy cơ cao — không cho aspirin, khám thai định kỳ và sàng lọc lại bằng lâm sàng ở mỗi lần khám, vì nguy cơ thấp không được lợi từ aspirin.

### 5.3. Phác đồ mẫu — Đơn thuốc điển hình [CỐT LÕI]

#### Phác đồ 1: Thai phụ nguy cơ cao tiền sản giật sinh non, 12 tuần, không tăng huyết áp mạn

**Đơn thuốc:**
1. Aspirin 150 mg — uống — 1 lần mỗi đêm sau ăn — từ 12 tuần tới 36 tuần
2. Acid folic 400 mcg — uống — 1 lần mỗi ngày — tới 12 tuần (theo chương trình bổ sung thai kỳ thường quy)
3. Canxi 1,5 g nguyên tố canxi mỗi ngày — uống — chia 3 lần — chỉ khi khẩu phần canxi dưới 800 mg mỗi ngày

**Giải thích đơn:**
- **Tại sao chọn aspirin 150 mg:** Liều này có bằng chứng thử nghiệm ASPRE mạnh nhất, giảm 62% tiền sản giật sinh non, và bắt đầu ở 12 tuần vẫn trong cửa sổ tái cấu trúc động mạch xoắn theo Rolnik 2017 [DATA VERIFIED].
- **Tại sao uống vào buổi đêm:** Aspirin buổi tối phù hợp nhịp sinh học của tiểu cầu và dễ nhớ thành thói quen trước khi ngủ, giúp tuân thủ tốt hơn.
- **Tại sao kèm canxi có điều kiện:** Canxi chỉ giảm tiền sản giật rõ rệt ở thai phụ ăn ít canxi, vì vậy phải hỏi chế độ ăn trước khi kê theo Hofmeyr 2018 [DATA VERIFIED].
- **Dặn bệnh nhân:** Uống đều mỗi đêm, không bỏ liều, báo ngay nếu ra máu bất thường, đau bụng dữ dội hoặc dị ứng, và tái khám đúng hẹn để kiểm tra huyết áp cùng tuân thủ.
- **Mốc đánh giá đáp ứng:** Tái khám 4 tuần sau để kiểm tra huyết áp và tuân thủ, siêu âm Doppler động mạch tử cung ở 19–24 tuần để đánh giá UtA-PI đã cải thiện chưa.

#### Phác đồ 2: Thai phụ tăng huyết áp mạn nhẹ, 10 tuần, đang dùng labetalol

**Đơn thuốc:**
1. Labetalol 200 mg — uống — 2 lần mỗi ngày — điều chỉnh để huyết áp dưới 140/90 mmHg (liều dùng trong ngày 200–2.400 mg — bảng liều ACOG PB 203, đối chiếu Bảng 4 toàn văn Park và cộng sự, 2021)
2. Aspirin 150 mg — uống — 1 lần mỗi đêm sau ăn — từ 12 tuần tới 36 tuần
3. Nifedipine phóng thích kéo dài 30 mg — uống — 1 lần mỗi ngày — thuốc thay thế nếu không dung nạp labetalol (liều dùng trong ngày 30–120 mg — bảng liều ACOG PB 203, đối chiếu Bảng 4 toàn văn Park và cộng sự, 2021)

**Giải thích đơn:**

- **Tại sao không ngừng thuốc hạ huyết áp khi có thai:** Ngừng thuốc đột ngột làm huyết áp tăng vọt và tăng nguy cơ tiền sản giật chồng, trong khi điều trị để huyết áp dưới 140/90 mmHg giảm biến cố gộp từ 37,0% xuống 30,2% mà không tăng thai nhỏ so với tuổi thai theo Tita 2022 [DATA VERIFIED].

- **Tại sao labetalol là lựa chọn đầu tay:** Labetalol an toàn trong thai kỳ, không gây quái thai, và là 1 trong 3 thuốc hạ huyết áp được ACOG 2019 khuyến cáo cho thai kỳ cùng nifedipine và methyldopa [GUIDELINE VERIFIED].

- **Tại sao vẫn cho aspirin dù hiệu quả có thể kém:** Aspirin vẫn có thể có lợi ở 1 số thai phụ tăng huyết áp mạn, nhưng phải theo dõi sát như chưa được dự phòng, vì nhóm này có thể không đáp ứng theo Shen 2021 [DATA VERIFIED].

- **Theo dõi đặc biệt:** Đo huyết áp tại nhà 2 lần mỗi ngày, xét nghiệm protein niệu và chức năng thận mỗi 4 tuần, siêu âm tăng trưởng thai mỗi 4 tuần từ 28 tuần, và chuyển tuyến trên ngay khi huyết áp khó kiểm soát hoặc xuất hiện protein niệu mới.

- **Thuốc tuyệt đối tránh:** Ức chế men chuyển (ACE inhibitor), chẹn thụ thể angiotensin (ARB) và thuốc ức chế renin trực tiếp, vì gây quái thai và suy thận thai nhi.

### 5.4. Hướng dẫn Theo dõi & Tái khám

&emsp;**Tiêu chí nhập viện / theo dõi nội trú:** Huyết áp ≥160/110 mmHg, tiền sản giật nặng với bất kỳ dấu hiệu nặng nào, sản giật, phù phổi, tiểu cầu <100.000/microL, men gan tăng gấp 2 lần, creatinine >1,1 mg/dL, thai chậm tăng trưởng nặng kèm Doppler rốn bất thường.

&emsp;**Tiêu chí xuất viện / chuyển ngoại trú:** Huyết áp dưới 140/90 mmHg ổn định, không triệu chứng thần kinh, xét nghiệm ổn định hoặc cải thiện, thai ổn định trên monitoring, thai phụ hiểu dấu hiệu cần quay lại ngay.

&emsp;**Lịch tái khám ngoại trú cho thai phụ nguy cơ cao đã dùng aspirin:**

- **Lần 1 (4 tuần sau khi bắt đầu aspirin):**
  - *Mục tiêu đánh giá:* Kiểm tra tuân thủ uống thuốc, huyết áp, tác dụng phụ chảy máu.
  - *Xét nghiệm / Hình ảnh:* Đo huyết áp 2 tay, que thử nước tiểu.
  - *Điều chỉnh điều trị:* Nhắc lại cách uống thuốc nếu tuân thủ kém, tăng cường theo dõi nếu huyết áp bắt đầu tăng.

- **Lần 2 (19–24 tuần):**
  - *Mục tiêu đánh giá:* Đánh giá UtA-PI và tăng trưởng thai, phát hiện sớm tiền sản giật.
  - *Xét nghiệm / Hình ảnh:* Siêu âm hình thái thai, Doppler động mạch tử cung và động mạch rốn.
  - *Điều chỉnh điều trị:* Chuyển tuyến trên nếu UtA-PI vẫn rất cao hoặc thai chậm tăng trưởng.

- **Lần 3 (28–32 tuần):**
  - *Mục tiêu đánh giá:* Phát hiện tiền sản giật khởi phát, đánh giá tăng trưởng thai.
  - *Xét nghiệm / Hình ảnh:* Công thức máu, men gan, creatinine, protein niệu, siêu âm tăng trưởng thai.
  - *Điều chỉnh điều trị:* Nhập viện nếu có dấu hiệu nặng, cho corticosteroid trưởng thành phổi thai nếu có nguy cơ sinh non.

- **Dài hạn (sau 36 tuần):**
  - *Mục tiêu đánh giá:* Quyết định thời điểm sinh, theo dõi hậu sản.
  - *Xét nghiệm / Hình ảnh:* Theo dõi huyết áp, xét nghiệm máu, monitoring tim thai.
  - *Điều chỉnh điều trị:* Sinh ở 37 tuần nếu tiền sản giật không có dấu hiệu nặng, sinh sớm hơn nếu có dấu hiệu nặng.

&emsp;**Dấu hiệu cần tái khám sớm (trước lịch hẹn):** Đau đầu nặng không đỡ bằng paracetamol → tới viện ngay; nhìn mờ hoặc nhìn thấy đốm sáng → tới viện ngay; đau hạ sườn phải dữ dội → tới viện ngay; khó thở hoặc phù tăng nhanh → tới viện ngay; thai máy ít hẳn → tới viện ngay.

&emsp;**Tiêu chí chuyển tuyến / hội chẩn chuyên khoa:** Tiền sản giật nặng, sản giật, HELLP, phù phổi, suy thận cấp → chuyển ngay tới bệnh viện tuyến trung ương có hồi sức tích cực sản khoa và hồi sức sơ sinh; thai phụ tăng huyết áp mạn khó kiểm soát → hội chẩn tim mạch và sản khoa tuyến trên.

### 5.5. Khi đã chẩn đoán tiền sản giật — xử trí cấp cứu và thời điểm sinh [CỐT LÕI]

&emsp;**Mục tiêu:** Ngăn sản giật và biến chứng nặng ở mẹ, đồng thời cho thai đủ thời gian trưởng thành phổi trước khi sinh.

&emsp;**Magnesium sulfate:** Thuốc dự phòng và điều trị sản giật, không phải thuốc hạ huyết áp, dùng cho thai phụ tiền sản giật nặng hoặc sản giật theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;**Liều magnesium sulfate theo phác đồ Zuspan:** Liều nạp 4 g truyền tĩnh mạch trong 20 phút, sau đó duy trì 1 g mỗi giờ truyền tĩnh mạch liên tục tới 24 giờ sau sinh hoặc sau cơn co giật cuối cùng.

&emsp;**Theo dõi khi truyền magnesium sulfate:** Phản xạ gân xương, nhịp thở (ít nhất 12 lần mỗi phút), lượng nước tiểu (ít nhất 30 mL mỗi giờ), và chuẩn bị sẵn canxi gluconate 1 g truyền tĩnh mạch để giải độc nếu mất phản xạ hoặc suy hô hấp.

&emsp;**Hạ huyết áp nặng:** Khi huyết áp ≥160/110 mmHg, hạ huyết áp trong 30–60 phút bằng labetalol 20 mg tiêm tĩnh mạch, nhắc lại 40 mg rồi 80 mg mỗi 10 phút (tối đa 300 mg), hoặc hydralazine 5–10 mg tiêm tĩnh mạch, hoặc nifedipine 10 mg uống, theo ACOG 2020 [GUIDELINE VERIFIED].

&emsp;**Điểm dừng magnesium sulfate (đính chính 26/12/2026 — bản trước thiếu điểm dừng):** Ngừng hoặc giảm truyền ngay và gọi hồi sức nếu mất phản xạ gân xương, nhịp thở dưới 12 lần mỗi phút, nước tiểu dưới 30 mL mỗi giờ, hoặc suy thận; giải độc bằng canxi gluconate 1 g (10 mL dung dịch 10%) truyền tĩnh mạch chậm trong khoảng 10 phút kèm hỗ trợ hô hấp. Suy thận phải giảm liều duy trì và theo dõi nồng độ magnesium. Tổng thời gian thường không quá 24 giờ sau sinh hoặc sau cơn co giật cuối; co giật tái phát khi đang truyền thì bolus thêm 2–4 g tĩnh mạch chậm theo hội chẩn, đồng thời loại trừ nguyên nhân khác, không tăng truyền vô hạn.

&emsp;**Điểm dừng hạ huyết áp cấp (đính chính 26/12/2026):** Mục tiêu là đưa huyết áp xuống dưới ngưỡng nặng (khoảng 140–150/90–100 mmHg), không hạ về bình thường trong vài phút. Labetalol tĩnh mạch tối đa cộng dồn 300 mg, tránh khi hen, suy tim mất bù, nhịp chậm/block nhĩ thất; hydralazine 5–10 mg tĩnh mạch nhắc lại mỗi 20–40 phút theo đáp ứng, chú ý tụt huyết áp và nhịp tim thai; nifedipine 10 mg uống nhắc lại mỗi 20 phút tối đa 50 mg trong giờ đầu theo phác đồ ACOG, không ngậm dưới lưỡi. Không đáp ứng sau liều tối đa của một thuốc thì đổi thuốc/hội chẩn hồi sức, theo dõi huyết áp mỗi 10–15 phút và tim thai liên tục trong lúc hạ áp.

&emsp;**Corticosteroid trưởng thành phổi thai:** Betamethasone 12 mg tiêm bắp, 2 liều cách nhau 24 giờ, cho thai phụ có nguy cơ sinh non trước 34 tuần.

&emsp;**Thời điểm sinh theo ACOG 2020:** Tiền sản giật không có dấu hiệu nặng ở 37 tuần trở đi thì sinh, tiền sản giật nặng thì sinh ở 34 tuần sau khi đã cho corticosteroid, tiền sản giật nặng trước 34 tuần có thể theo dõi nội trú chặt chẽ nếu mẹ và thai ổn định và không có chống chỉ định [GUIDELINE VERIFIED].

![Lưu đồ điều trị tiền sản giật nặng: nhập phòng sinh, đánh giá mẹ và thai, cân nhắc magnesium sulfate, điều trị tăng huyết áp nặng; nếu có chống chỉ định với điều trị bảo tồn (triệu chứng dai dẳng, tăng huyết áp nặng, sản giật, phù phổi, HELLP, suy thận, rối loạn đông máu, bong nhau, thai suy) thì sinh ngay; nếu không có chống chỉ định thì theo dõi 24–48 giờ đầu (corticosteroid trưởng thành phổi, đánh giá thường xuyên, xét nghiệm hàng ngày) rồi quản lý nội trú tiếp tục và sinh ở 34 tuần. Nhãn tiếng Anh trong hình: MgSO4 = magnesium sulfate, HELLP = hemolysis, elevated liver enzymes, low platelets. Nguồn: Dr. Vijayachandar, Wikimedia Commons. Giấy phép: CC BY-SA 4.0.](images/05_dieu_tri_tien_san_giat_nang.jpg)

&emsp;Hình trên là lưu đồ xử trí tiền sản giật nặng: điểm quyết định là có hay không có chống chỉ định với điều trị bảo tồn, và điểm này phải được đánh giá lại mỗi ngày vì tình trạng có thể đổi chiều bất cứ lúc nào.

&emsp;Ví dụ: thai phụ 33 tuần, tiền sản giật nặng, huyết áp 165/112 mmHg, tiểu cầu 90.000/microL, đã cho betamethasone đủ 2 liều — cho magnesium sulfate, hạ huyết áp, và sinh ở 34 tuần nếu ổn định, hoặc sinh ngay nếu xuất hiện sản giật, phù phổi hoặc bong nhau.

### 5.6. Canxi và các biện pháp dự phòng khác

&emsp;**Canxi:** Chỉ định cho thai phụ có khẩu phần canxi dưới 800 mg mỗi ngày, liều 1,5–2 g canxi nguyên tố mỗi ngày chia 3 lần, bắt đầu sau 20 tuần theo FIGO 2019 và WHO 2011 [GUIDELINE VERIFIED].

&emsp;**Vitamin D:** Thiếu vitamin D liên quan tăng nguy cơ tiền sản giật trong 1 số nghiên cứu quan sát, nhưng bổ sung vitamin D thường quy để dự phòng tiền sản giật chưa được khuyến cáo, chỉ bổ sung khi thiếu theo khuyến cáo chung cho thai kỳ.

&emsp;**Magnesium uống:** Không khuyến cáo dự phòng thường quy, chỉ dùng magnesium sulfate đường tĩnh mạch trong sản giật hoặc tiền sản giật nặng gần sinh.

&emsp;**Heparin trọng lượng phân tử thấp (LMWH):** Không khuyến cáo dự phòng tiền sản giật ở thai phụ không có hội chứng antiphospholipid, chỉ cân nhắc trong hội chứng antiphospholipid kết hợp aspirin.

&emsp;**Nghỉ ngơi và hạn chế vận động:** Không khuyến cáo dự phòng tiền sản giật, vì không có bằng chứng giảm tiền sản giật và có thể tăng nguy cơ huyết khối tĩnh mạch.

&emsp;**Chế độ ăn và chất chống oxy hóa:** Vitamin C, vitamin E và lycopene không được khuyến cáo dự phòng tiền sản giật, vì phân tích gộp không thấy lợi ích theo WHO 2011 [GUIDELINE VERIFIED].

### 🛑 DỪNG 1 PHÚT — TỰ KIỂM TRA

> 1. Thai phụ 13 tuần, nguy cơ FMF 1:60, không dị ứng aspirin — cho aspirin liều nào, uống tới khi nào?
> 2. Thai phụ tiền sản giật nặng đang truyền magnesium sulfate, mất phản xạ gối và thở 8 lần mỗi phút — xử trí ngay là gì?
>
> *(Đáp án: 1. Aspirin 150 mg mỗi đêm từ 13 tuần tới 36 tuần theo FIGO 2019, vì nguy cơ ≥1:100 và vẫn trong cửa sổ 11–14 tuần. 2. Ngừng truyền magnesium sulfate ngay, cho canxi gluconate 1 g truyền tĩnh mạch, hỗ trợ hô hấp và gọi hồi sức cấp cứu, vì đây là ngộ độc magnesium.)*

---

## 6. LƯU ĐỒ QUYẾT ĐỊNH LÂM SÀNG

### 6.1. Lưu đồ từ sàng lọc quý 1 tới sinh [CỐT LÕI]

**Thai phụ tới khám thai quý 1 (11–13 tuần 6 ngày)**

**Bước 1: Có dấu hiệu cấp cứu không?**
├── CÓ → 🛑 Huyết áp ≥160/110 mmHg, co giật, khó thở, đau hạ sườn phải dữ dội → xử trí cấp cứu ngay, dừng quy trình sàng lọc ngoại trú
└── KHÔNG → **Bước 2: Sàng lọc quý 1 bằng FMF triple test?**
    ├── CÓ → Đo yếu tố mẹ + MAP + PlGF + UtA-PI, tính nguy cơ bằng máy tính FMF
    │         → **Bước 3: Nguy cơ ≥1:100?**
    │             ├── CÓ → ✅ Nguy cơ cao → aspirin 150 mg mỗi đêm 11–14 tuần tới 36 tuần + theo dõi sát
    │             └── KHÔNG → **Bước 4: Nguy cơ 1:101–1:1000?**
    │                 ├── CÓ → ⚠️ Nguy cơ trung bình → theo dõi sát, cân nhắc aspirin theo yếu tố nguy cơ
    │                 └── KHÔNG → ✅ Nguy cơ thấp → khám thai định kỳ thường quy
    └── KHÔNG → ⚠️ Plan B: Sàng lọc bằng yếu tố mẹ + MAP, nếu nguy cơ trung bình–cao thì đo thêm PlGF + UtA-PI (sàng lọc nối tiếp)

**Giải thích từng bước:**
1. **Bước 1 — Có dấu hiệu cấp cứu không:** Hỏi và đo huyết áp trước mọi quy trình sàng lọc, vì thai phụ đã có tiền sản giật nặng thì sàng lọc quý 1 không còn ý nghĩa, xử trí cấp cứu mới là ưu tiên.
2. **Bước 2 — Sàng lọc quý 1 bằng FMF triple test:** Thu thập đủ 4 thành phần (yếu tố mẹ, MAP, PlGF, UtA-PI) trong cùng 1 lần khám 11–13 tuần 6 ngày, vì thiếu 1 thành phần thì hiệu quả sàng lọc giảm rõ rệt.
3. **Bước 3 — Nguy cơ ≥1:100:** Ngưỡng này tách nhóm nguy cơ cao cần aspirin khỏi nhóm còn lại, và là ngưỡng FIGO 2019 khuyến cáo dùng cho mọi thai phụ.
4. **Bước 4 — Nguy cơ trung bình:** Nhóm 1:101–1:1000 không đủ tiêu chuẩn aspirin theo FMF, nhưng vẫn cần theo dõi sát hơn thai phụ nguy cơ thấp, vì 1 số sẽ tiến triển thành tiền sản giật.

**Sau 20 tuần — thai phụ nghi ngờ tiền sản giật:**

**Bước 1: Có dấu hiệu nặng không?**
├── CÓ → 🛑 Nhập viện ngay, magnesium sulfate nếu có chỉ định, hạ huyết áp nặng trong 30–60 phút, chuẩn bị sinh
└── KHÔNG → **Bước 2: Đo PlGF hoặc tỉ số sFlt-1/PlGF?**
    ├── Tỉ số ≤38 → ✅ Loại trừ ngắn hạn, theo dõi ngoại trú, đánh giá lại sau 1 tuần
    └── Tỉ số >38 → ⚠️ Theo dõi sát nội trú hoặc ngoại trú sát, đánh giá lại sau vài ngày

> **Plan A / Plan B:** Plan A khi có đủ PlGF và UtA-PI thì dùng FMF triple test đầy đủ. Plan B khi không có PlGF hoặc UtA-PI thì sàng lọc bằng yếu tố mẹ + MAP cho tất cả, chỉ đo PlGF và UtA-PI cho nhóm nguy cơ trung bình–cao (sàng lọc nối tiếp theo FIGO 2019), và tuyệt đối không dùng yếu tố mẹ 1 mình làm sàng lọc chính vì tỉ lệ phát hiện chỉ 5% theo ACOG 2013.

---

## 7. SAI LẦM THƯỜNG GẶP — LÂM SÀNG

| Sai lầm | Hậu quả | Cách tránh |
|---|---|---|
| Chỉ sàng lọc thai phụ có vẻ nguy cơ, bỏ qua thai phụ khỏe mạnh | Bỏ sót hơn 1 nửa số ca tiền sản giật sinh non | Sàng lọc phổ cập cho mọi thai phụ ở 11–13 tuần theo FIGO 2019 |
| Cho aspirin 81 mg sau 16 tuần cho thai phụ nguy cơ cao | Gần như không dự phòng được tiền sản giật sinh non | Bắt đầu aspirin trước 16 tuần, tốt nhất 11–14 tuần, liều 150 mg |
| Chẩn đoán tiền sản giật chỉ khi có protein niệu | Bỏ sót tiền sản giật không protein niệu kèm tổn thương cơ quan | Dùng định nghĩa ISSHP 2018: protein niệu hoặc tổn thương cơ quan |
| Cho thai phụ nặng về nhà hẹn tái khám | Tiến triển thành sản giật, phù phổi hoặc bong nhau tại nhà | Nhập viện ngay khi có bất kỳ dấu hiệu nặng nào |
| Ngừng thuốc hạ huyết áp khi thai phụ có thai | Huyết áp tăng vọt, tăng nguy cơ tiền sản giật chồng | Tiếp tục labetalol, nifedipine hoặc methyldopa, điều chỉnh liều để huyết áp dưới 140/90 mmHg |
| Dùng tỉ số sFlt-1/PlGF >38 để chẩn đoán chắc chắn tiền sản giật | Chẩn đoán quá mức, sinh non không cần thiết | Nhớ giá trị dự báo dương tính chỉ 36,7%, tỉ số cao cần theo dõi và đánh giá lại |
| Quên hỏi tuân thủ aspirin ở mỗi lần tái khám | Thai phụ bỏ liều mà bác sĩ không biết, mất hiệu quả dự phòng | Hỏi trực tiếp số viên đã uống và đếm thuốc còn lại ở mỗi lần khám |
| Truyền dịch quá nhiều cho thai phụ tiền sản giật nặng | Phù phổi do quá tải dịch | Hạn chế dịch truyền, theo dõi SpO2 và lượng nước tiểu liên tục |

---

## 8. BẢNG THUỐC VÀ LIỀU DÙNG [THAM KHẢO]

&emsp;Bảng liều dưới đây theo bảng liều thuốc hạ huyết áp thai kỳ của ACOG PB 203, đã đối chiếu trực tiếp với Bảng 4 toàn văn của Park và cộng sự (2021).

- **Aspirin:**
  - *Liều & Đường dùng:* 150 mg — uống — 1 lần mỗi đêm
  - *Chỉ định:* Dự phòng tiền sản giật sinh non ở thai phụ nguy cơ cao
  - *Chống chỉ định:* Dị ứng aspirin/NSAID, loét dạ dày tá tràng hoạt động, hen nặng do aspirin, rối loạn đông máu nặng
  - *Ghi chú:* Bắt đầu 11–14 tuần, dừng 36 tuần; tuân thủ ≥90% mới đạt hiệu quả tối đa
- **Canxi nguyên tố:**
  - *Liều & Đường dùng:* 1,5–2 g — uống — chia 3 lần mỗi ngày
  - *Chỉ định:* Thai phụ có khẩu phần canxi dưới 800 mg mỗi ngày
  - *Chống chỉ định:* Sỏi thận canxi, tăng canxi máu
  - *Ghi chú:* Bắt đầu sau 20 tuần; không uống cùng lúc với sắt vì giảm hấp thu cả 2
- **Magnesium sulfate:**
  - *Liều & Đường dùng:* Liều nạp 4 g truyền tĩnh mạch trong 20 phút, duy trì 1 g mỗi giờ
  - *Chỉ định:* Dự phòng và điều trị sản giật ở tiền sản giật nặng
  - *Chống chỉ định:* Nhược cơ nặng, suy thận nặng không theo dõi được
  - *Ghi chú:* Theo dõi phản xạ gân xương, nhịp thở và lượng nước tiểu; chuẩn bị canxi gluconate giải độc. Điểm dừng: mất phản xạ, thở dưới 12 lần mỗi phút hoặc nước tiểu dưới 30 mL mỗi giờ thì ngừng/giảm truyền ngay (đính chính 26/12/2026)
- **Labetalol:**
  - *Liều & Đường dùng:* 200–2.400 mg mỗi ngày — uống — chia 2–3 lần; cấp cứu: 20 mg tiêm tĩnh mạch, nhắc lại 40 mg rồi 80 mg mỗi 10 phút, tối đa cộng dồn 300 mg (đính chính 26/12/2026)
  - *Chỉ định:* Hạ huyết áp mạn thai kỳ và tăng huyết áp nặng, ưu tiên khi cần kiểm soát nhịp tim nhanh kèm theo
  - *Chống chỉ định:* Hen phế quản, suy tim mất bù, block nhĩ thất độ 2–3
  - *Ghi chú:* Thuốc đầu tay trong thai kỳ theo ACOG PB 203; liều theo bảng liều đã đối chiếu toàn văn (Park và cộng sự, 2021)
- **Nifedipine phóng thích kéo dài:**
  - *Liều & Đường dùng:* 30–120 mg mỗi ngày — uống — 1 lần mỗi ngày; cấp cứu: nifedipine 10 mg uống
  - *Chỉ định:* Hạ huyết áp mạn thai kỳ và tăng huyết áp nặng, lựa chọn khi không dùng được chẹn beta
  - *Chống chỉ định:* Hẹp động mạch chủ nặng, nhồi máu cơ tim cấp
  - *Ghi chú:* Tránh nifedipine ngậm dưới lưỡi vì hạ huyết áp quá nhanh và khó kiểm soát
- **Methyldopa:**
  - *Liều & Đường dùng:* 500–3.000 mg mỗi ngày — uống — chia 2–3 lần
  - *Chỉ định:* Hạ huyết áp mạn thai kỳ
  - *Chống chỉ định:* Bệnh gan hoạt động, trầm cảm nặng
  - *Ghi chú:* An toàn lâu đời nhất trong thai kỳ, nhưng gây buồn ngủ và hiệu quả hạ huyết áp chậm
- **Betamethasone:**
  - *Liều & Đường dùng:* 12 mg — tiêm bắp — 2 liều cách nhau 24 giờ
  - *Chỉ định:* Trưởng thành phổi thai khi có nguy cơ sinh non trước 34 tuần
  - *Chống chỉ định:* Nhiễm trùng ối chưa điều trị
  - *Ghi chú:* Cho đủ 2 liều trước khi sinh nếu thời gian cho phép

### 8.1 Checklist An toàn Trước khi Kê Đơn

Trước khi kê aspirin dự phòng, xác nhận:
- [ ] Tuổi thai chính xác: ___ tuần → còn trong cửa sổ 11–14 tuần không?
- [ ] Kết quả sàng lọc quý 1 hoặc danh sách yếu tố nguy cơ đã có: nguy cơ = ___
- [ ] Tiền sử dị ứng aspirin/NSAID: có hay không?
- [ ] Tiền sử loét dạ dày tá tràng, hen, rối loạn đông máu: có hay không?
- [ ] Thuốc đang dùng có tương tác nguy hiểm không? (thuốc chống đông, NSAID khác)
- [ ] Đã giải thích cho thai phụ dấu hiệu cần tái khám ngay (ra máu, đau bụng, dị ứng) chưa?
- [ ] Đã hẹn ngày tái khám kiểm tra tuân thủ và huyết áp chưa?

Trước khi kê labetalol cho thai phụ tăng huyết áp mạn, xác nhận:
- [ ] Huyết áp hiện tại: ___ mmHg → có vượt ngưỡng điều trị 140/90 mmHg không?
- [ ] Tiền sử hen phế quản, suy tim, block nhĩ thất: có hay không?
- [ ] Chức năng thận và protein niệu nền đã có kết quả chưa?
- [ ] Thuốc hạ huyết áp đang dùng có phải ACE inhibitor hoặc ARB không? (nếu có thì phải đổi ngay)

### 8.2 Điều chỉnh liều theo dân số đặc biệt

- **Suy thận (eGFR < 30):** Aspirin vẫn dùng được với liều dự phòng, nhưng magnesium sulfate phải giảm liều và theo dõi nồng độ chặt chẽ — *Cơ chế tích lũy:* Magnesium thải trừ qua thận, suy thận làm magnesium tích lũy gây ngộ độc — *Theo dõi:* Phản xạ gân xương, nhịp thở, lượng nước tiểu.
- **Suy gan nặng:** Tránh aspirin liều cao nếu có rối loạn đông máu do suy gan — *Chuyển hóa tại gan:* Aspirin và thuốc hạ huyết áp chuyển hóa tại gan, suy gan làm tăng tác dụng và tác dụng phụ — *Theo dõi:* Men gan, tiểu cầu, INR.
- **Đa thai:** Nguy cơ tiền sản giật cao hơn thai đơn, sàng lọc và aspirin vẫn áp dụng, nhưng ngưỡng nguy cơ và liều aspirin cần hội chẩn chuyên khoa — *Theo dõi:* Siêu âm tăng trưởng thai mỗi 2–3 tuần từ 28 tuần.
- **Phụ nữ có thai lần đầu trên 40 tuổi:** Nguy cơ tiền sản giật cao, sàng lọc quý 1 bắt buộc, aspirin dự phòng nếu nguy cơ cao — *Theo dõi:* Huyết áp và protein niệu ở mỗi lần khám.
- **Cho con bú:** Aspirin liều thấp và labetalol an toàn khi cho con bú, methyldopa cũng an toàn — *Bài tiết qua sữa:* Lượng thuốc qua sữa rất ít, không ảnh hưởng trẻ bú mẹ.

---

## 9. ÁP DỤNG TẠI VIỆT NAM

### 9.1. Thực hành tại Việt Nam [CỐT LÕI]

&emsp;**Tình hình dịch tễ tại Việt Nam:** Chưa có số liệu quốc gia đầy đủ về tỉ lệ tiền sản giật, nhưng tăng huyết áp thai kỳ là 1 trong các nguyên nhân hàng đầu gây tử vong mẹ tại Việt Nam, và tỉ lệ thai phụ khám thai muộn sau quý 1 còn cao ở nhiều địa phương.

&emsp;**Thuốc và xét nghiệm sẵn có:** Aspirin 100 mg có sẵn rộng rãi tại Việt Nam, aspirin 150 mg ít sẵn hơn nên thực hành thường dùng 100 mg mỗi đêm hoặc 81 mg, cần lưu ý liều 100 mg vẫn nằm trong khoảng có hiệu quả khi bắt đầu trước 16 tuần theo Roberge 2018 [DATA VERIFIED].

&emsp;**Xét nghiệm PlGF và sFlt-1/PlGF:** Chưa sẵn có tại nhiều bệnh viện tuyến tỉnh, chủ yếu có tại bệnh viện tuyến trung ương và 1 số phòng xét nghiệm tư nhân lớn, vì vậy sàng lọc quý 1 tại tuyến tỉnh thường dựa vào yếu tố mẹ và MAP.

&emsp;**Siêu âm Doppler động mạch tử cung:** Có tại hầu hết bệnh viện tuyến tỉnh có siêu âm sản khoa, nhưng đo UtA-PI chuẩn cần bác sĩ siêu âm được đào tạo và chứng chỉ FMF, hiện còn ít tại Việt Nam.

&emsp;**Hướng dẫn của Bộ Y tế:** Việt Nam chưa có guideline riêng về sàng lọc tiền sản giật quý 1, thực hành hiện nay áp dụng guideline quốc tế (FIGO 2019, ACOG 2020, NICE 2019) và hướng dẫn chăm sóc thai kỳ của Bộ Y tế.

&emsp;**Khác biệt thực hành tại Việt Nam:** Thai phụ Việt Nam thường ăn ít canxi hơn khuyến cáo, vì vậy bổ sung canxi 1,5–2 g mỗi ngày có ý nghĩa dự phòng lớn hơn ở các nước phát triển, và cần hỏi chế độ ăn trước khi quyết định.

&emsp;**Plan A (đủ nguồn lực, tuyến trung ương):** Sàng lọc FMF triple test đầy đủ ở 11–13 tuần 6 ngày, aspirin 150 mg mỗi đêm cho nhóm nguy cơ cao, xét nghiệm PlGF và tỉ số sFlt-1/PlGF khi nghi ngờ sau 20 tuần, theo dõi sát tại khoa sản có hồi sức tích cực.

&emsp;**Plan B (thiếu nguồn lực, tuyến tỉnh và tuyến huyện):** Sàng lọc bằng yếu tố mẹ và MAP cho tất cả thai phụ, chuyển thai phụ nguy cơ trung bình–cao lên tuyến trên để đo PlGF và UtA-PI, aspirin 100 mg mỗi đêm cho nhóm nguy cơ cao từ 12 tuần, và tuyệt đối không để thai phụ nguy cơ cao khám thai thưa mà không có kế hoạch theo dõi huyết áp.

&emsp;**Điều không được suy diễn:** Không được dùng yếu tố mẹ 1 mình để kết luận thai phụ nguy cơ thấp là an toàn tuyệt đối, vì sàng lọc yếu tố mẹ chỉ phát hiện 5% tiền sản giật sinh non theo ACOG 2013, và thai phụ nguy cơ thấp vẫn cần đo huyết áp ở mỗi lần khám.

&emsp;**Ngưỡng chuyển tuyến:** Thai phụ nguy cơ rất cao (1:2 tới 1:10), thai phụ tăng huyết áp mạn khó kiểm soát, thai phụ có dấu hiệu nặng, hoặc thai phụ nghi ngờ tiền sản giật mà cơ sở không làm được xét nghiệm PlGF → chuyển tuyến trên ngay, không chờ tới lịch tái khám.

---

## 10. CASE LÂM SÀNG [NÂNG CAO]

### Case 1: Thai phụ 12 tuần, nguy cơ cao, chưa từng khám thai

**Bệnh nhân:** Thai phụ 38 tuổi, mang thai lần đầu, BMI 32 kg/m2, tiền sử gia đình mẹ bị tiền sản giật, thụ thai bằng IVF, tới khám thai lần đầu lúc 12 tuần, huyết áp 128/82 mmHg, chưa làm xét nghiệm gì.

**Câu hỏi:** Cần làm gì trong lần khám này, và có cho aspirin không?

**Đáp án:**

1. Nhận diện nguy cơ: thai phụ có nhiều yếu tố nguy cơ (tuổi 38, mang thai lần đầu, BMI 32, tiền sử gia đình, IVF) nên thuộc nhóm nguy cơ cao, cần sàng lọc quý 1 ngay vì đã 12 tuần, sắp hết cửa sổ.

2. Dữ kiện thay đổi quyết định: kết quả FMF triple test (MAP, PlGF, UtA-PI) sẽ xác định nguy cơ chính xác, nhưng ngay cả khi chưa có kết quả thì yếu tố nguy cơ đã đủ để cân nhắc aspirin.

3. Hành động ngay: làm sàng lọc FMF triple test trong lần khám này, bắt đầu aspirin 150 mg mỗi đêm ngay khi có nguy cơ ≥1:100 hoặc đủ yếu tố nguy cơ cao.

4. Theo dõi: tái khám 4 tuần sau kiểm tra tuân thủ và huyết áp, siêu âm Doppler ở 19–24 tuần.

5. Vì sao các lựa chọn sai không phù hợp: chờ tới 20 tuần mới sàng lọc thì đã hết cửa sổ aspirin, và chỉ dựa vào huyết áp hiện tại bình thường để kết luận an toàn là sai vì tiền sản giật chưa khởi phát ở quý 1.

### Case 2: Thai phụ 30 tuần nghi ngờ tiền sản giật, tỉ số sFlt-1/PlGF thấp

**Bệnh nhân:** Thai phụ 30 tuần, mang thai lần đầu, huyết áp 148/96 mmHg đo 2 lần cách nhau 5 giờ, protein niệu âm tính, đau đầu nhẹ, tỉ số sFlt-1/PlGF là 25, xét nghiệm máu bình thường, thai tăng trưởng bình thường.

**Câu hỏi:** Có nhập viện không, và kế hoạch theo dõi là gì?

**Đáp án:**

1. Nhận diện nguy cơ: thai phụ có tăng huyết áp thai kỳ, chưa đủ tiêu chí tiền sản giật, không có dấu hiệu nặng, vì vậy không phải cấp cứu.

2. Dữ kiện thay đổi quyết định: tỉ số sFlt-1/PlGF 25 nằm dưới ngưỡng 38, giá trị dự báo âm tính 99,3% cho việc không bị tiền sản giật trong 1 tuần tới theo Zeisler 2016.

3. Hành động ngay: theo dõi ngoại trú sát, dặn thai phụ tự đo huyết áp tại nhà, hẹn tái khám sau 1 tuần với xét nghiệm máu và nước tiểu đầy đủ.

4. Theo dõi: đánh giá lại tỉ số sFlt-1/PlGF và huyết áp sau 1 tuần, nhập viện ngay nếu xuất hiện đau đầu nặng, nhìn mờ, đau hạ sườn phải hoặc huyết áp ≥160/110 mmHg.

5. Vì sao các lựa chọn sai không phù hợp: nhập viện ngay là quá mức vì không có dấu hiệu nặng và tỉ số thấp, nhưng cho về nhà không hẹn tái khám là nguy hiểm vì tăng huyết áp thai kỳ có thể tiến triển thành tiền sản giật.

### Case 3: Thai phụ tăng huyết áp mạn, 34 tuần, tiền sản giật nặng

**Bệnh nhân:** Thai phụ 34 tuần, tăng huyết áp mạn từ trước thai, đang dùng labetalol, nay huyết áp 168/115 mmHg, đau đầu dữ dội, nhìn mờ, tiểu cầu 88.000/microL, men gan AST 110 IU/L, creatinine 1,3 mg/dL, protein niệu 3+, thai chậm tăng trưởng, Doppler động mạch rốn bất thường.

**Câu hỏi:** Xử trí cấp cứu và thời điểm sinh là gì?

**Đáp án:**

1. Nhận diện nguy cơ: đây là tăng huyết áp mạn chồng tiền sản giật nặng với nhiều dấu hiệu nặng cùng lúc (huyết áp nặng, tiểu cầu thấp, men gan tăng, creatinine tăng, thai chậm tăng trưởng), là cấp cứu sản khoa.

2. Dữ kiện thay đổi quyết định: tuổi thai 34 tuần đã đủ để sinh sau khi cho corticosteroid, và thai chậm tăng trưởng kèm Doppler bất thường nghĩa là nhau đã suy nặng.

3. Hành động ngay: nhập viện cấp cứu, cho magnesium sulfate liều nạp 4 g truyền tĩnh mạch trong 20 phút rồi duy trì 1 g mỗi giờ, hạ huyết áp bằng labetalol tiêm tĩnh mạch, cho betamethasone trưởng thành phổi thai nếu chưa cho đủ, chuẩn bị sinh.

4. Theo dõi: theo dõi phản xạ gân xương, nhịp thở, lượng nước tiểu và SpO2 liên tục, monitoring tim thai liên tục, hội chẩn hồi sức sơ sinh.

5. Vì sao các lựa chọn sai không phù hợp: tiếp tục theo dõi bảo tồn kéo dài là sai vì mẹ đã có nhiều dấu hiệu nặng và thai đã suy, còn hạ huyết áp đơn thuần mà không cho magnesium sulfate thì không ngăn được sản giật, vì magnesium sulfate mới là thuốc dự phòng co giật.

---

## 11. TIPS THỰC HÀNH (CLINICAL PEARLS) [THAM KHẢO]

1. Sàng lọc tiền sản giật cho tất cả thai phụ ở 11–13 tuần, không chỉ nhóm có vẻ nguy cơ, vì hơn 1 nửa số ca xảy ra ở thai phụ không có yếu tố nguy cơ rõ rệt.
2. FMF triple test là phương pháp sàng lọc tốt nhất hiện nay, phát hiện 75% tiền sản giật sinh non với tỉ lệ dương tính giả 10%.
3. Aspirin 150 mg mỗi đêm là liều có bằng chứng mạnh nhất, không phải 81 mg, và phải bắt đầu 11–14 tuần.
4. Bắt đầu aspirin sau 16 tuần thì gần như mất tác dụng, vì vậy đừng hẹn thai phụ nguy cơ cao tái khám muộn mà chưa sàng lọc.
5. Dừng aspirin ở 36 tuần để tránh chảy máu khi sinh, vì đã đủ thời gian dự phòng.
6. Hỏi tuân thủ aspirin ở mỗi lần tái khám: thai phụ uống ≥90% số viên thuốc mới đạt hiệu quả tối đa.
7. Thai phụ tăng huyết áp mạn dù uống aspirin vẫn phải theo dõi sát, vì aspirin có thể không đủ hiệu quả ở nhóm này.
8. Canxi 1,5–2 g mỗi ngày chỉ cho thai phụ ăn ít canxi, hỏi chế độ ăn trước khi kê.
9. Magnesium sulfate chỉ dùng trong tiền sản giật nặng hoặc sản giật, không dùng để dự phòng thường quy.
10. Heparin trọng lượng phân tử thấp không dự phòng tiền sản giật ở thai phụ thường, trừ hội chứng antiphospholipid.
11. Máy tính nguy cơ FMF miễn phí tại fetalmedicine.org, dùng cho mọi thai phụ 11–14 tuần.
12. Tỉ số sFlt-1/PlGF ≤38 loại trừ tiền sản giật trong 1 tuần với độ tin cậy rất cao, dùng để quyết định theo dõi ngoại trú an toàn.
13. Đau hạ sườn phải dữ dội ở thai phụ quý 3 luôn phải nghĩ tới HELLP trước khi nghĩ tới đau dạ dày.
14. Sau tiền sản giật, dặn thai phụ theo dõi huyết áp, đường huyết và mỡ máu suốt đời, vì nguy cơ tim mạch tương lai tăng gấp nhiều lần.

---

## 11b. BỆNH HỌC CHUYÊN SÂU [NÂNG CAO]

### Cơ chế phân tử chuyên sâu

&emsp;Ở cấp độ phân tử, tiền sản giật bắt đầu từ rối loạn dung nạp miễn dịch mẹ–thai: tế bào diệt tự nhiên của tử cung (uterine natural killer cells, viết tắt uNK) không kích hoạt đủ thụ thể KIR để tế bào nuôi xâm nhập sâu, đặc biệt khi thai phụ mang kiểu gen KIR AA và thai mang kháng nguyên HLA-C2 của cha.

&emsp;Thiếu oxy nhau kích hoạt yếu tố HIF-1alpha, làm tăng phiên mã gen FLT1 và tăng tiết dạng hòa tan sFlt-1, đồng thời giảm phiên mã gen PGF và giảm tiết PlGF.

&emsp;Tỉ số sFlt-1/PlGF còn tương tác với hệ renin–angiotensin: thai phụ tiền sản giật tăng nhạy cảm với angiotensin II do xuất hiện tự kháng thể kháng thụ thể angiotensin AT1 (AT1-AA), làm mạch co thắt mạnh hơn với cùng nồng độ angiotensin II.

&emsp;Hệ bổ thể (complement) cũng bị hoạt hóa quá mức ở tiền sản giật, với C5a tăng cao gây tổn thương nội mô và hoạt hóa tiểu cầu, và đây là 1 hướng điều trị đang được nghiên cứu.

### Tranh luận trong y văn hiện tại — Mâu thuẫn

- **Mâu thuẫn 1 — Liều aspirin 81 mg hay 150 mg:** ACOG 2020 và USPSTF 2021 khuyến cáo 81 mg, FIGO 2019 khuyến cáo khoảng 150 mg, NICE 2019 khuyến cáo 75–150 mg, vì các guideline dựa vào các tập bằng chứng khác nhau và thuốc sẵn có khác nhau.
  - Dạy thế nào: Dạy liều 150 mg là liều có bằng chứng thử nghiệm ngẫu nhiên mạnh nhất (ASPRE), liều 81 mg là liều tối thiểu có bằng chứng, và khi thuốc 150 mg không sẵn có thì dùng 100 mg vẫn nằm trong khoảng có hiệu quả khi bắt đầu trước 16 tuần.
- **Mâu thuẫn 2 — Aspirin có dự phòng được tiền sản giật đủ tháng không:** Phân tích gộp Roberge 2018 cho thấy aspirin giảm tiền sản giật sinh non nhưng không giảm tiền sản giật đủ tháng, trong khi 1 số phân tích gộp cũ hơn gộp chung cả 2 nhóm và kết luận aspirin giảm mọi tiền sản giật.
  - Dạy thế nào: Dạy aspirin dự phòng tiền sản giật sinh non, không hứa dự phòng tiền sản giật đủ tháng, và thai phụ đủ tháng vẫn cần theo dõi huyết áp dù đã uống aspirin đúng.
- **Mâu thuẫn 3 — Aspirin ở thai phụ tăng huyết áp mạn:** Phân tích phụ ASPRE (Shen 2021, Wright 2017) cho thấy aspirin gần như không có hiệu quả ở nhóm tăng huyết áp mạn, trong khi thử nghiệm CHAP (Tita 2022) cho thấy điều trị huyết áp mạn tới dưới 140/90 mmHg lại giảm biến cố gộp rõ rệt.
  - Dạy thế nào: Dạy 2 can thiệp khác nhau cho 2 mục tiêu khác nhau: aspirin dự phòng tiền sản giật có thể kém hiệu quả ở nhóm tăng huyết áp mạn, nhưng kiểm soát huyết áp mạn vẫn có lợi, vì vậy làm cả 2 thay vì chỉ làm 1.
- **Mâu thuẫn 4 — Tỉ số sFlt-1/PlGF: xét nghiệm tốt hay chưa đủ tốt:** Zeisler 2016 cho thấy tỉ số ≤38 loại trừ bệnh trong 1 tuần rất tốt (giá trị dự báo âm tính 99,3%), nhưng tỉ số >38 dự báo bệnh trong 4 tuần chỉ ở mức trung bình (giá trị dự báo dương tính 36,7%).
  - Dạy thế nào: Dạy tỉ số này là xét nghiệm loại trừ mạnh và khẳng định yếu, dùng để quyết định ai được về nhà theo dõi và ai cần ở lại theo dõi sát, không dùng 1 mình để chẩn đoán hay quyết định sinh.
- **Mâu thuẫn 5 — Canxi dự phòng: hiệu quả thật hay chỉ ở nơi thiếu canxi:** Phân tích gộp Cochrane (Hofmeyr 2018) cho thấy canxi giảm tiền sản giật rõ nhất ở thai phụ ăn ít canxi và thai phụ nguy cơ cao, nhưng thử nghiệm lớn nhất trong phân tích gộp chỉ thấy giảm khiêm tốn, và hiệu quả ở thai phụ ăn đủ canxi chưa rõ ràng.
  - Dạy thế nào: Dạy canxi là dự phòng cho thai phụ ăn ít canxi, không kê thường quy cho mọi thai phụ, và ở Việt Nam cần hỏi chế độ ăn vì nhiều thai phụ ăn ít canxi.
- **Mâu thuẫn 6 — Sàng lọc FMF triple test hay sàng lọc bằng yếu tố mẹ:** FMF triple test phát hiện 75% tiền sản giật sinh non so với 41% của NICE và 5% của ACOG 2013, nhưng cần máy xét nghiệm PlGF, siêu âm Doppler chuẩn và phần mềm tính nguy cơ, trong khi sàng lọc yếu tố mẹ rẻ và làm được ở mọi nơi.
  - Dạy thế nào: Dạy FMF triple test là chuẩn vàng khi có đủ nguồn lực, sàng lọc nối tiếp là giải pháp khi thiếu nguồn lực, và tuyệt đối không dùng yếu tố mẹ 1 mình làm sàng lọc chính.
- **Mâu thuẫn 7 — Aspirin và cân nặng lúc sinh ở thai phụ đái tháo đường:** Phân tích phụ ASPRE (Rolnik 2025) cho thấy aspirin không tăng tỉ lệ trẻ lớn so với tuổi thai nói chung, nhưng ở thai phụ đái tháo đường từ trước, aspirin có thể liên quan tăng tỉ lệ trẻ lớn, và tương tác này có ý nghĩa thống kê.
  - Dạy thế nào: Dạy aspirin vẫn cho thai phụ đái tháo đường nguy cơ cao vì lợi ích dự phòng tiền sản giật vượt trội, nhưng theo dõi tăng trưởng thai sát hơn và không giấu nguy cơ này khi tư vấn.

---

## 11c. BẢNG TRA NHANH — 1 PHÚT TẠI PHÒNG KHÁM [THAM KHẢO]

> Dành cho bác sĩ cần tra nhanh khi đang khám. Không thay thế phần [CỐT LÕI].

| Câu hỏi lâm sàng | Trả lời nhanh |
|---|---|
| **Chẩn đoán tiền sản giật khi nào?** | Tăng huyết áp mới sau 20 tuần kèm protein niệu hoặc tổn thương cơ quan |
| **Sàng lọc quý 1 khi nào?** | 11–13 tuần 6 ngày, FMF triple test, ngưỡng nguy cơ cao ≥1:100 |
| **Aspirin liều nào, từ khi nào?** | 150 mg mỗi đêm, 11–14 tuần tới 36 tuần |
| **Xét nghiệm bắt buộc khi nghi ngờ?** | Công thức máu, men gan, creatinine, protein niệu, PlGF hoặc tỉ số sFlt-1/PlGF |
| **Chống chỉ định tuyệt đối không được quên?** | Dị ứng aspirin, loét dạ dày tá tràng hoạt động, rối loạn đông máu nặng |
| **Dấu hiệu cần nhập viện ngay?** | Huyết áp ≥160/110 mmHg, đau đầu nặng, nhìn mờ, đau hạ sườn phải, co giật, khó thở |
| **Khi nào chuyển tuyến?** | Tiền sản giật nặng, sản giật, HELLP, phù phổi, suy thận cấp |
| **Mục tiêu điều trị đo được?** | Không còn tiền sản giật sinh non, huyết áp dưới 140/90 mmHg ở tăng huyết áp mạn |

---

## 11d. SO SÁNH CÁC LIỀU ASPIRIN — Khi nào chọn liều nào? [THAM KHẢO]

> Bảng dưới đây là bảng so sánh duy nhất của bài về liều aspirin, mọi con số hiệu quả liều trong bài đều lấy từ bảng này.

| Liều aspirin | Bằng chứng chính | Khi nào chọn |
|---|---|---|
| 81 mg mỗi ngày | USPSTF 2021 khuyến cáo mức B, ACOG 2020 khuyến cáo | Khi chỉ có viên 81 mg, hoặc thai phụ không dung nạp liều cao |
| 100 mg mỗi đêm | Nằm trong khoảng liều có hiệu quả khi bắt đầu trước 16 tuần theo Roberge 2018 | Khi Việt Nam chỉ sẵn viên 100 mg, là liều thực hành phổ biến nhất trong nước |
| 150 mg mỗi đêm | ASPRE 2017: giảm tiền sản giật sinh non từ 4,3% xuống 1,6%, OR 0,38 | Liều ưu tiên khi có thuốc, cho mọi thai phụ nguy cơ cao theo FIGO 2019 |

---

## 11e. DẤU HIỆU ĐÁP ỨNG ĐIỀU TRỊ

**Đáp ứng tốt — tiếp tục phác đồ hiện tại:**
- Huyết áp ổn định dưới 140/90 mmHg, không xuất hiện protein niệu hay tổn thương cơ quan mới.
- UtA-PI giảm ở siêu âm 19–24 tuần so với quý 1, thai tăng trưởng bình thường.
- Thai phụ uống aspirin đều mỗi đêm, không có tác dụng phụ chảy máu hay dị ứng.
- Thời gian kỳ vọng thấy cải thiện: UtA-PI cải thiện rõ nhất trước 20 tuần, hiệu quả dự phòng đánh giá được khi thai qua 37 tuần mà không bị tiền sản giật.

**Thất bại điều trị — cần xem xét thay đổi:**
- Xuất hiện tiền sản giật dù đã uống aspirin đúng liều và đúng thời điểm, đặc biệt ở thai phụ tăng huyết áp mạn hoặc nguy cơ ước tính rất cao.
- Bước tiếp theo khi thất bại: chuyển sang xử trí tiền sản giật đã chẩn đoán (nhập viện, magnesium sulfate nếu nặng, quyết định thời điểm sinh), không tăng liều aspirin vì đã hết cửa sổ dự phòng.

**Không phải thất bại — giải thích cho bệnh nhân:**
- Xuất hiện tiền sản giật đủ tháng dù đã uống aspirin đúng: aspirin chỉ dự phòng tiền sản giật sinh non, không dự phòng tiền sản giật đủ tháng, vì vậy đây không phải lỗi của thai phụ hay của thuốc.
- UtA-PI vẫn cao ở 19–24 tuần dù đã uống aspirin: UtA-PI cải thiện trung bình theo nhóm, không phải thai phụ nào cũng cải thiện rõ, và vẫn cần theo dõi sát thay vì kết luận aspirin vô dụng.

---

## 11f. CÂU HỎI BỆNH NHÂN THƯỜNG HỎI (Patient FAQ) [THAM KHẢO]

**"Tôi có phải uống aspirin suốt thai kỳ không?"**
→ Không, chỉ uống từ 11–14 tuần tới 36 tuần, sau đó dừng để tránh chảy máu khi sinh.

**"Aspirin có hại cho thai không?"**
→ Aspirin liều thấp an toàn trong thai kỳ, không tăng dị tật bẩm sinh, không tăng chảy máu nặng hay bong nhau, và không làm tăng tỉ lệ trẻ lớn so với tuổi thai nói chung.

**"Tôi khỏe mạnh, vì sao phải sàng lọc tiền sản giật?"**
→ Vì hơn 1 nửa số ca tiền sản giật xảy ra ở thai phụ không có yếu tố nguy cơ rõ rệt, và sàng lọc quý 1 phát hiện được nhóm nguy cơ cao khi thai phụ còn hoàn toàn khỏe mạnh.

**"Tôi đã uống aspirin thì có chắc không bị tiền sản giật không?"**
→ Không chắc chắn tuyệt đối: aspirin giảm 62% tiền sản giật sinh non, vẫn còn 1 phần nguy cơ, vì vậy vẫn cần khám thai định kỳ và đo huyết áp ở mỗi lần khám.

**"Tôi bị tăng huyết áp mạn, uống aspirin có đủ không?"**
→ Chưa đủ: thai phụ tăng huyết áp mạn cần vừa uống aspirin vừa kiểm soát huyết áp dưới 140/90 mmHg và theo dõi sát hơn, vì aspirin có thể kém hiệu quả ở nhóm này.

**"Xét nghiệm PlGF có đau không, bao lâu có kết quả?"**
→ Chỉ là xét nghiệm máu thường quy, kết quả trả trong vài giờ, và giúp bác sĩ quyết định thai phụ được về nhà theo dõi hay cần nhập viện.

---

## 12. TÓM TẮT — 10 ĐIỂM CẦN NHỚ

1. Tiền sản giật theo ISSHP 2018 là tăng huyết áp mới sau 20 tuần kèm protein niệu hoặc tổn thương cơ quan, protein niệu không bắt buộc.
2. Cơ chế bệnh sinh có 2 giai đoạn: xâm nhập tế bào nuôi nông làm động mạch xoắn không tái cấu trúc, rồi nhau thiếu máu gây mất cân bằng sFlt-1/PlGF và rối loạn nội mô toàn thân.
3. Sàng lọc quý 1 bằng FMF triple test (yếu tố mẹ, MAP, PlGF, UtA-PI) phát hiện 75% tiền sản giật sinh non, vượt xa sàng lọc chỉ bằng yếu tố mẹ.
4. Ngưỡng nguy cơ cao là ≥1:100, và mọi thai phụ đều nên được sàng lọc ở 11–13 tuần 6 ngày theo FIGO 2019.
5. Aspirin 150 mg mỗi đêm từ 11–14 tuần tới 36 tuần giảm 62% tiền sản giật sinh non ở nhóm nguy cơ cao theo thử nghiệm ASPRE.
6. Aspirin phải bắt đầu trước 16 tuần mới có hiệu quả, và hiệu quả phụ thuộc tuân thủ: uống ≥90% số viên thuốc mới đạt hiệu quả tối đa.
7. Aspirin chỉ dự phòng tiền sản giật sinh non, không dự phòng tiền sản giật đủ tháng, và có thể kém hiệu quả ở thai phụ tăng huyết áp mạn.
8. Tỉ số sFlt-1/PlGF ≤38 loại trừ tiền sản giật trong 1 tuần với giá trị dự báo âm tính 99,3%, tỉ số >38 cần theo dõi sát vì giá trị dự báo dương tính chỉ 36,7%.
9. Tiền sản giật nặng cần nhập viện, magnesium sulfate dự phòng sản giật, hạ huyết áp nặng trong 30–60 phút, và sinh ở 34 tuần nếu ổn định.
10. Canxi 1,5–2 g mỗi ngày chỉ cho thai phụ ăn ít canxi, và thai phụ sau tiền sản giật cần theo dõi tim mạch suốt đời vì nguy cơ suy tim, bệnh mạch vành và đột quỵ tăng gấp nhiều lần.

---

### 🛑 TỰ KIỂM TRA CUỐI BÀI

> 1. Thai phụ 12 tuần, nguy cơ FMF 1:80, dị ứng nhẹ với ibuprofen nhưng chưa từng dùng aspirin — có cho aspirin 150 mg không, và cần hỏi thêm gì?
> 2. Thai phụ 32 tuần, huyết áp 150/98 mmHg, tỉ số sFlt-1/PlGF là 90, xét nghiệm máu bình thường — xử trí nào là đúng: cho về nhà, nhập viện ngay, hay theo dõi sát ngoại trú?
> 3. Vì sao 1 thai phụ 25 tuần mới tới khám lần đầu không còn được lợi nhiều từ aspirin dự phòng?
>
> *(Đáp án: 1. Cần hỏi kỹ tiền sử dị ứng aspirin và NSAID: dị ứng ibuprofen có thể đi kèm dị ứng aspirin chéo, nếu chỉ dị ứng nhẹ với ibuprofen mà chưa rõ với aspirin thì hội chẩn chuyên khoa dị ứng trước khi cho, không tự ý cho ngay. 2. Theo dõi sát ngoại trú hoặc nội trú ngắn hạn với đánh giá lại sau vài ngày, vì tỉ số >38 dự báo tiền sản giật trong 4 tuần với giá trị dự báo dương tính 36,7%, chưa đủ để chẩn đoán và sinh ngay, nhưng cũng không an toàn để cho về nhà không theo dõi khi đã tăng huyết áp. 3. Vì cửa sổ tái cấu trúc động mạch xoắn đã đóng lại sau 16 tuần, aspirin lúc này không còn cải thiện UtA-PI và không dự phòng được tiền sản giật sinh non, việc cần làm là theo dõi sát và phát hiện sớm.)*

---

## 13. TÀI LIỆU THAM KHẢO

**Quy tắc annotation tag (BẮT BUỘC NĂM NHÃN DUY NHẤT — `verify_claims.py` sẽ check):**

| Tag | Khi dùng |
|---|---|
| `[FETCHED]` | Tối thiểu — metadata đã fetch, PMID tồn tại (cấm claim định lượng) |
| `[ABSTRACT VERIFIED]` | Claim định tính đã đối chiếu chính xác với abstract |
| `[DATA VERIFIED]` | Số liệu cụ thể (RR, CI, %, n=) đã đối chiếu với abstract/full text có quote/artifact |
| `[FULL TEXT VERIFIED]` | Claim/số liệu đã đối chiếu từ toàn văn bài báo có artifact toàn văn |
| `[GUIDELINE VERIFIED]` | Khuyến cáo từ guideline chính thức qua `verify_guidelines.py` |

*Lưu ý:* Cấm tuyệt đối 5 nhãn cũ `[ABSTRACT MATCH]`, `[FULL VERIFIED]`, `[DIRECTION ONLY]`, `[TEXTBOOK]`, `[Thông tin cơ bản - LLM verified]`.

**Format reference:**

1. **Rolnik et al. (2017)** "Aspirin versus Placebo in Pregnancies at High Risk for Preterm Preeclampsia." *New England Journal of Medicine.* Xem §14, mục 1. [DATA VERIFIED]
2. **Poon et al. (2019)** "The International Federation of Gynecology and Obstetrics (FIGO) initiative on pre-eclampsia: A pragmatic guide for first-trimester screening and prevention." *International Journal of Gynaecology and Obstetrics.* Xem §14, mục 2. [DATA VERIFIED]
3. **Rolnik et al. (2017)** "ASPRE trial: performance of screening for preterm pre-eclampsia." *Ultrasound in Obstetrics and Gynecology.* Xem §14, mục 3. [DATA VERIFIED]
4. **Chaemsaithong et al. (2022)** "First trimester preeclampsia screening and prediction." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 4. [DATA VERIFIED]
5. **O'Gorman et al. (2016)** "Competing risks model in screening for preeclampsia by maternal factors and biomarkers at 11–13 weeks gestation." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 5. [DATA VERIFIED]
6. **Roberge et al. (2017)** "The role of aspirin dose on the prevention of preeclampsia and fetal growth restriction: systematic review and meta-analysis." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 6. [DATA VERIFIED]
7. **Roberge et al. (2018)** "Aspirin for the prevention of preterm and term preeclampsia: systematic review and metaanalysis." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 7. [DATA VERIFIED]
8. **Wright et al. (2017)** "Aspirin for Evidence-Based Preeclampsia Prevention trial: influence of compliance on beneficial effect of aspirin in prevention of preterm preeclampsia." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 8. [DATA VERIFIED]
9. **Wright et al. (2017)** "Aspirin for Evidence-Based Preeclampsia Prevention trial: effect of aspirin in prevention of preterm preeclampsia in subgroups of women according to their characteristics and medical and obstetrical history." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 9. [DATA VERIFIED]
10. **Shen et al. (2021)** "ASPRE trial: risk factors for development of preterm pre-eclampsia despite aspirin prophylaxis." *Ultrasound in Obstetrics and Gynecology.* Xem §14, mục 10. [DATA VERIFIED]
11. **Nicolaides et al. (2024)** "First-trimester prediction of preterm pre-eclampsia and prophylaxis by aspirin: Effect on spontaneous and iatrogenic preterm birth." *BJOG: An International Journal of Obstetrics and Gynaecology.* Xem §14, mục 11. [DATA VERIFIED]
12. **Zeisler et al. (2016)** "Predictive Value of the sFlt-1:PlGF Ratio in Women with Suspected Preeclampsia." *New England Journal of Medicine.* Xem §14, mục 12. [DATA VERIFIED]
13. **Verlohren et al. (2012)** "The sFlt-1/PlGF ratio in different types of hypertensive pregnancy disorders and its prognostic potential in preeclamptic patients." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 13. [ABSTRACT VERIFIED]
14. **Duhig et al. (2019)** "Placental growth factor testing to assess women with suspected pre-eclampsia: a multicentre, pragmatic, stepped-wedge cluster-randomised controlled trial." *The Lancet.* Xem §14, mục 14. [DATA VERIFIED]
15. **Hofmeyr et al. (2018)** "Calcium supplementation during pregnancy for preventing hypertensive disorders and related problems." *Cochrane Database of Systematic Reviews.* Xem §14, mục 15. [DATA VERIFIED]
16. **Tita et al. (2022)** "Treatment for Mild Chronic Hypertension during Pregnancy." *New England Journal of Medicine.* Xem §14, mục 16. [DATA VERIFIED]
17. **Altman et al. (2002)** "Do women with pre-eclampsia, and their babies, benefit from magnesium sulphate? The Magpie Trial: a randomised placebo-controlled trial." *The Lancet.* Xem §14, mục 17. [DATA VERIFIED]
18. **Wu et al. (2017)** "Preeclampsia and Future Cardiovascular Health: A Systematic Review and Meta-Analysis." *Circulation: Cardiovascular Quality and Outcomes.* Xem §14, mục 18. [DATA VERIFIED]
19. **Bartsch et al. (2016)** "Clinical risk factors for pre-eclampsia determined in early pregnancy: systematic review and meta-analysis of large cohort studies." *BMJ.* Xem §14, mục 19. [DATA VERIFIED]
20. **Rolnik et al. (2023)** "ASPRE trial: effects of aspirin on mean arterial blood pressure and uterine artery pulsatility index trajectories in pregnancy." *Ultrasound in Obstetrics and Gynecology.* Xem §14, mục 20. [DATA VERIFIED]
21. **Rolnik et al. (2024)** "Aspirin for evidence-based preeclampsia prevention trial: effects of aspirin on maternal serum pregnancy-associated plasma protein A and placental growth factor trajectories in pregnancy." *American Journal of Obstetrics and Gynecology.* Xem §14, mục 21. [DATA VERIFIED]
22. **Rolnik et al. (2025)** "Aspirin, Birthweight, and Large-For-Gestational-Age Neonates: A Secondary Analysis of the ASPRE Trial." *BJOG: An International Journal of Obstetrics and Gynaecology.* Xem §14, mục 22. [FULL TEXT VERIFIED]
23. **Henderson et al. (2021)** "Aspirin Use to Prevent Preeclampsia and Related Morbidity and Mortality: US Preventive Services Task Force Recommendation Statement." *JAMA.* Xem §14, mục 23. [DATA VERIFIED]
24. **American College of Obstetricians and Gynecologists (2020)** "Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222." *Obstetrics and Gynecology.* Xem §14, mục 24. [GUIDELINE VERIFIED]
25. **American College of Obstetricians and Gynecologists (2019)** "ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy." *Obstetrics and Gynecology.* Xem §14, mục 25. [GUIDELINE VERIFIED]
26. **Brown et al. (2018)** "Hypertensive Disorders of Pregnancy: ISSHP Classification, Diagnosis, and Management Recommendations for International Practice." *Hypertension.* Xem §14, mục 26. [FETCHED]

**Tài liệu tham khảo bổ sung không có số định danh PubMed trong bundle:**

27. **National Institute for Health and Care Excellence (2019)** "Hypertension in pregnancy: diagnosis and management." *NICE Guideline NG133.* [GUIDELINE VERIFIED]
28. **World Health Organization (2011)** "WHO recommendations for prevention and treatment of pre-eclampsia and eclampsia." *World Health Organization.* [GUIDELINE VERIFIED]

### Giới hạn bằng chứng

&emsp;Kiểm tra trích dẫn (citation_audit) ngày 05/12/2026: 27 trích dẫn, 27 đạt, **0 WARN, 0 BLOCK**.

&emsp;Các giới hạn còn lại của bài:

- ISSHP 2018 (xem §14, mục 26) không có tóm tắt trên PubMed hay Europe PMC, vì vậy phần tóm tắt §14 mục 26 chỉ dựa trên tiêu đề, tạp chí và loại tài liệu, không dựa trên số liệu trong tóm tắt.
- Tóm tắt của Wright 2017 về tuân thủ aspirin (xem §14, mục 8) trên Europe PMC bị cắt giữa câu, bài dạy nội dung này thận trọng, chỉ so sánh các nhóm tuân thủ trong nhánh aspirin.
- Tóm tắt của Rolnik 2025 về cân nặng lúc sinh (xem §14, mục 22) trên Europe PMC bị cắt ngắn, các số liệu về trẻ lớn so với tuổi thai đã được đối chiếu trực tiếp với toàn văn (PMC12411660).
- Các liều labetalol 200–2.400 mg mỗi ngày, nifedipine 30–120 mg mỗi ngày và methyldopa 500–3.000 mg mỗi ngày là bảng liều ACOG PB 203, đã đối chiếu trực tiếp với Bảng 4 toàn văn của Park và cộng sự (2021) trên PMC (xem §14, mục 27); không còn dựa vào bản tóm tắt thứ cấp.
- Liều aspirin 81 mg mỗi ngày được xác nhận trong tóm tắt của Henderson và cộng sự (2021) (xem §14, mục 23), trong đó nêu rõ khuyến cáo dùng aspirin liều thấp (81 mg/d) sau 12 tuần thai; toàn văn ACOG PB 222 không truy xuất được và tóm tắt của bulletin không nêu liều cụ thể.
- NICE NG133 (2019) được xác nhận qua trang guideline công khai của NICE, không có số định danh PubMed trong bundle.

---

## 14. TÓM TẮT PMID — BẰNG CHỨNG ĐỊNH TÍNH

*Các tóm tắt dưới đây viết định tính, không ghi số liệu cụ thể, để người học nắm được ý chính của từng nguồn mà không bị nhiễu bởi con số.*
*Số liệu định lượng đầy đủ đã được dạy trong thân bài kèm nhãn verification tương ứng.*

1. **Rolnik et al.** "Aspirin versus Placebo in Pregnancies at High Risk for Preterm Preeclampsia." *New England Journal of Medicine*, 2017. PMID: 28657417. [DATA VERIFIED]
&emsp;Thử nghiệm ngẫu nhiên, mù đôi, có đối chứng giả dược, thực hiện tại nhiều trung tâm ở nhiều nước, gồm thai phụ đơn thai nguy cơ cao tiền sản giật sinh non theo sàng lọc quý một. Thai phụ được phân ngẫu nhiên vào nhóm aspirin liều cao mỗi ngày hoặc nhóm giả dược, từ đầu quý hai tới gần cuối thai kỳ. Kết quả cho thấy tiền sản giật sinh non xảy ra ít hơn rõ rệt ở nhóm aspirin, với khác biệt có ý nghĩa thống kê, trong khi tuân thủ uống thuốc tốt và không có khác biệt đáng kể về biến cố bất lợi ở trẻ sơ sinh hay biến cố bất lợi khác giữa hai nhóm. Tác giả kết luận aspirin liều cao ở thai phụ nguy cơ cao làm giảm tỉ lệ tiền sản giật sinh non so với giả dược.

2. **Poon et al.** "The International Federation of Gynecology and Obstetrics (FIGO) initiative on pre-eclampsia: A pragmatic guide for first-trimester screening and prevention." *International Journal of Gynaecology and Obstetrics*, 2019. PMID: 31111484. [DATA VERIFIED]
&emsp;Hướng dẫn của Liên đoàn Sản phụ khoa Quốc tế về sàng lọc và dự phòng tiền sản giật trong quý một, tổng hợp bằng chứng toàn cầu và đưa ra khuyến cáo thực hành cho nhiều mức nguồn lực khác nhau. Tài liệu mô tả tiền sản giật là rối loạn đa hệ thống, trình bày định nghĩa theo ISSHP, phân loại theo thời điểm sinh, và giải thích cơ chế hai giai đoạn từ xâm nhập tế bào nuôi nông tới rối loạn nội mô. Tài liệu khuyến cáo sàng lọc phổ cập cho mọi thai phụ bằng xét nghiệm kết hợp quý một, ngưỡng nguy cơ cao, aspirin dự phòng liều cao mỗi đêm cho nhóm nguy cơ cao, và bổ sung canxi cho thai phụ ăn ít canxi, kèm phương án sàng lọc nối tiếp khi nguồn lực hạn chế.

3. **Rolnik et al.** "ASPRE trial: performance of screening for preterm pre-eclampsia." *Ultrasound in Obstetrics and Gynecology*, 2017. PMID: 28741785. [DATA VERIFIED]
&emsp;Nghiên cứu sàng lọc tiền cứu, đa trung tâm, đánh giá hiệu quả của thuật toán kết hợp quý một trong dân số tham gia thử nghiệm ASPRE, gồm số lượng lớn thai phụ đơn thai được sàng lọc ở tuần thai đầu quý hai. Thuật toán kết hợp yếu tố mẹ, huyết áp động mạch trung bình, chỉ số xung động mạch tử cung, PAPP-A và PlGF. Kết quả cho thấy tỉ lệ phát hiện tiền sản giật sinh non cao, tỉ lệ phát hiện tiền sản giật đủ tháng thấp hơn, với tỉ lệ dương tính giả ở mức chấp nhận được, và hiệu quả tương đương nghiên cứu phát triển thuật toán trước đó. Tác giả kết luận sàng lọc kết hợp quý một có hiệu quả tốt trong thực hành.

4. **Chaemsaithong et al.** "First trimester preeclampsia screening and prediction." *American Journal of Obstetrics and Gynecology*, 2022. PMID: 32682859. [DATA VERIFIED]
&emsp;Bài tổng quan về sàng lọc và dự báo tiền sản giật trong quý một, so sánh phương pháp sàng lọc bằng yếu tố mẹ của ACOG và NICE với mô hình dự báo kết hợp của Fetal Medicine Foundation. Tài liệu cho thấy sàng lọc chỉ bằng yếu tố mẹ có hiệu quả thấp, trong khi xét nghiệm kết hợp gồm yếu tố mẹ, huyết áp động mạch trung bình, chỉ số xung động mạch tử cung và PlGF có tỉ lệ phát hiện cao hơn hẳn với cùng tỉ lệ dương tính giả. Tài liệu cũng mô tả aspirin giảm tiền sản giật sinh non, số thai phụ cần sàng lọc để phòng một ca bệnh, và yêu cầu chuẩn hóa đo lường cùng kiểm soát chất lượng các dấu ấn sinh học.

5. **O'Gorman et al.** "Competing risks model in screening for preeclampsia by maternal factors and biomarkers at 11–13 weeks gestation." *American Journal of Obstetrics and Gynecology*, 2016. PMID: 26297382. [DATA VERIFIED]
&emsp;Nghiên cứu phát triển mô hình nguy cơ cạnh tranh để sàng lọc tiền sản giật, dùng dữ liệu sàng lọc tiền cứu ở số lượng lớn thai phụ đơn thai tại hai bệnh viện ở Anh, với định lý Bayes kết hợp nguy cơ tiên nghiệm từ yếu tố mẹ với các dấu ấn sinh học. Kết quả cho thấy ở thai phụ sau này bị tiền sản giật, chỉ số xung động mạch tử cung và huyết áp động mạch trung bình tăng, trong khi PAPP-A và PlGF giảm, và độ lệch khỏi bình thường càng lớn khi tiền sản giật khởi phát càng sớm. Sàng lọc kết hợp dự báo phần lớn tiền sản giật sinh non và gần một nửa tiền sản giật đủ tháng, vượt xa sàng lọc chỉ bằng yếu tố mẹ, và việc thêm PAPP-A không cải thiện thêm hiệu quả.

6. **Roberge et al.** "The role of aspirin dose on the prevention of preeclampsia and fetal growth restriction: systematic review and meta-analysis." *American Journal of Obstetrics and Gynecology*, 2017. PMID: 27640943. [DATA VERIFIED]
&emsp;Tổng quan hệ thống và phân tích gộp các thử nghiệm ngẫu nhiên so sánh aspirin với giả dược hoặc không điều trị trong thai kỳ, gồm hàng chục thử nghiệm với số lượng lớn thai phụ, phân tầng theo tuổi thai bắt đầu aspirin và liều dùng. Kết quả cho thấy khi aspirin bắt đầu sớm, liều càng cao càng giảm tiền sản giật, tiền sản giật nặng và thai chậm tăng trưởng, với quan hệ liều–đáp ứng rõ rệt. Khi aspirin bắt đầu muộn, hiệu quả giảm hẳn và không còn quan hệ liều–đáp ứng, cũng không giảm tiền sản giật nặng hay thai chậm tăng trưởng. Tác giả kết luận thai phụ nguy cơ cao cần được xác định sớm trong thai kỳ để dùng aspirin dự phòng.

7. **Roberge et al.** "Aspirin for the prevention of preterm and term preeclampsia: systematic review and metaanalysis." *American Journal of Obstetrics and Gynecology*, 2018. PMID: 29138036. [DATA VERIFIED]
&emsp;Tổng quan hệ thống và phân tích gộp các thử nghiệm ngẫu nhiên đánh giá tác dụng dự phòng của aspirin, gồm nhiều thử nghiệm với số lượng lớn thai phụ, phân tích riêng tiền sản giật sinh non và tiền sản giật đủ tháng. Kết quả cho thấy aspirin làm giảm tiền sản giật sinh non nhưng không có tác dụng đáng kể với tiền sản giật đủ tháng, và hiệu quả giảm tiền sản giật sinh non chỉ rõ khi aspirin bắt đầu sớm với liều đủ cao, kể cả trong các nghiên cứu chất lượng tốt. Tác giả kết luận aspirin giảm tiền sản giật sinh non chứ không giảm tiền sản giật đủ tháng, và chỉ khi bắt đầu sớm với liều đủ cao.

8. **Wright et al.** "Aspirin for Evidence-Based Preeclampsia Prevention trial: influence of compliance on beneficial effect of aspirin in prevention of preterm preeclampsia." *American Journal of Obstetrics and Gynecology*, 2017. PMID: 28888591. [DATA VERIFIED]
&emsp;Phân tích phụ của thử nghiệm ASPRE, xem xét ảnh hưởng của mức độ tuân thủ uống thuốc tới hiệu quả dự phòng tiền sản giật sinh non của aspirin, với tuân thủ đo bằng tỉ lệ số viên thuốc đã uống so với số viên được kê. Kết quả cho thấy tiền sản giật sinh non xảy ra ít hơn hẳn ở nhóm aspirin tuân thủ tốt so với nhóm aspirin tuân thủ kém, và tác dụng có lợi của aspirin dường như phụ thuộc vào tuân thủ. Tác giả kết luận cần nhấn mạnh tuân thủ khi kê aspirin dự phòng.

9. **Wright et al.** "Aspirin for Evidence-Based Preeclampsia Prevention trial: effect of aspirin in prevention of preterm preeclampsia in subgroups of women according to their characteristics and medical and obstetrical history." *American Journal of Obstetrics and Gynecology*, 2017. PMID: 28784417. [DATA VERIFIED]
&emsp;Phân tích phụ của thử nghiệm ASPRE, xem xét hiệu quả của aspirin trong các nhóm nhỏ thai phụ phân theo tuổi, chủng tộc, cách thụ thai, hút thuốc, tiền sử gia đình, tiền sử sản khoa và tiền sử tăng huyết áp mạn. Kết quả cho thấy không có khác biệt hiệu quả theo hầu hết đặc điểm, trừ nhóm tăng huyết áp mạn: ở nhóm này aspirin không cho thấy lợi ích, trong khi ở nhóm không tăng huyết áp mạn aspirin giảm rõ rệt tiền sản giật sinh non, và khác biệt càng rõ ở nhóm tuân thủ tốt. Tác giả kết luận hiệu quả aspirin khác nhau theo tiền sử tăng huyết áp mạn.

10. **Shen et al.** "ASPRE trial: risk factors for development of preterm pre-eclampsia despite aspirin prophylaxis." *Ultrasound in Obstetrics and Gynecology*, 2021. PMID: 33998099. [DATA VERIFIED]
&emsp;Phân tích phụ của thử nghiệm ASPRE, tìm yếu tố nguy cơ tiền sản giật sinh non dù đã dùng aspirin dự phòng, trên thai phụ đơn thai nguy cơ cao theo thuật toán FMF. Kết quả cho thấy tương tác giữa aspirin và tăng huyết áp mạn có ý nghĩa thống kê, nghĩa là aspirin không có tác dụng ở thai phụ tăng huyết áp mạn so với thai phụ không tăng huyết áp mạn. Các yếu tố dự báo độc lập gồm PlGF thấp và nhóm nguy cơ ước tính rất cao, với nguy cơ tăng gấp nhiều lần so với nhóm nguy cơ thấp hơn trong nhóm nguy cơ cao. Tác giả kết luận thai phụ nguy cơ rất cao, tăng huyết áp mạn và PlGF thấp có nguy cơ tiền sản giật sinh non dù đã dùng aspirin.

11. **Nicolaides et al.** "First-trimester prediction of preterm pre-eclampsia and prophylaxis by aspirin: Effect on spontaneous and iatrogenic preterm birth." *BJOG: An International Journal of Obstetrics and Gynaecology*, 2024. PMID: 37749709. [DATA VERIFIED]
&emsp;Phân tích phụ kết hợp dữ liệu nghiên cứu SPREE và thử nghiệm ASPRE, đánh giá khả năng dự báo sinh non và tác dụng của aspirin trong dự phòng sinh non. Kết quả cho thấy xét nghiệm kết hợp quý một dự báo tốt sinh non do tiền sản giật nhưng dự báo kém sinh non tự phát và sinh non do nguyên nhân khác, và aspirin dự phòng được phần lớn sinh non do tiền sản giật nhưng gần như không giảm sinh non tự phát hay sinh non do nguyên nhân khác. Tác giả kết luận sàng lọc và aspirin có tác dụng chọn lọc trên sinh non do tiền sản giật.

12. **Zeisler et al.** "Predictive Value of the sFlt-1:PlGF Ratio in Women with Suspected Preeclampsia." *New England Journal of Medicine*, 2016. PMID: 26735990. [DATA VERIFIED]
&emsp;Nghiên cứu quan sát tiền cứu, đa trung tâm, nhằm tìm ngưỡng tỉ số sFlt-1 trên PlGF có giá trị dự báo tiền sản giật ngắn hạn ở thai phụ đơn thai nghi ngờ tiền sản giật từ giữa quý hai tới cuối quý ba. Nghiên cứu gồm nhóm phát triển ngưỡng và nhóm khẳng định ngưỡng, với ngưỡng được chọn sau phân tích nhóm đầu. Kết quả cho thấy tỉ số thấp dự báo không bị tiền sản giật trong tuần tới với độ tin cậy rất cao, độ nhạy và độ đặc hiệu tốt, trong khi tỉ số cao dự báo tiền sản giật trong bốn tuần tới với giá trị dự báo dương tính ở mức trung bình. Tác giả kết luận tỉ số thấp có thể dùng để dự báo ngắn hạn không bị tiền sản giật ở thai phụ nghi ngờ.

13. **Verlohren et al.** "The sFlt-1/PlGF ratio in different types of hypertensive pregnancy disorders and its prognostic potential in preeclamptic patients." *American Journal of Obstetrics and Gynecology*, 2012. PMID: 22000672. [ABSTRACT VERIFIED]
&emsp;Nghiên cứu đo sFlt-1 và PlGF trong huyết thanh ở thai phụ bình thường, thai phụ tiền sản giật, thai phụ tăng huyết áp thai kỳ và thai phụ tăng huyết áp mạn, để xem tỉ số sFlt-1 trên PlGF có phân biệt được các thể tăng huyết áp thai kỳ hay không. Kết quả cho thấy tỉ số ở thai phụ tiền sản giật tăng cao đáng kể so với nhóm chứng và so với thai phụ tăng huyết áp thai kỳ hay tăng huyết áp mạn. Tác giả kết luận tỉ số sFlt-1 trên PlGF là công cụ đáng tin cậy để phân biệt các thể rối loạn tăng huyết áp thai kỳ và xác định thai phụ có nguy cơ sinh sớm.

14. **Duhig et al.** "Placental growth factor testing to assess women with suspected pre-eclampsia: a multicentre, pragmatic, stepped-wedge cluster-randomised controlled trial." *The Lancet*, 2019. PMID: 30948284. [DATA VERIFIED]
&emsp;Thử nghiệm ngẫu nhiên theo cụm, dạng nêm bậc thang, đa trung tâm tại Vương quốc Anh, đánh giá xét nghiệm PlGF kèm thuật toán xử trí ở thai phụ nghi ngờ tiền sản giật từ 20 tuần tới gần cuối quý ba. Các đơn vị sản khoa được phân ngẫu nhiên theo thời điểm bắt đầu can thiệp, với nhóm can thiệp được biết kết quả PlGF và nhóm chứng không được biết kết quả. Kết quả cho thấy thời gian tới chẩn đoán tiền sản giật rút ngắn rõ rệt khi biết kết quả PlGF, biến cố nặng ở mẹ giảm, trong khi biến cố chu sinh và tuổi thai lúc sinh không khác nhau. Tác giả kết luận nên áp dụng xét nghiệm PlGF cho thai phụ nghi ngờ tiền sản giật.

15. **Hofmeyr et al.** "Calcium supplementation during pregnancy for preventing hypertensive disorders and related problems." *Cochrane Database of Systematic Reviews*, 2018. PMID: 30277579. [DATA VERIFIED]
&emsp;Tổng quan Cochrane cập nhật, đánh giá tác dụng của bổ sung canxi trong thai kỳ đối với rối loạn tăng huyết áp thai kỳ và kết cục mẹ con, gồm hàng chục nghiên cứu với số lượng lớn thai phụ, phân tích riêng canxi liều cao so với giả dược và theo chế độ ăn canxi nền. Kết quả cho thấy canxi liều cao giảm nguy cơ tăng huyết áp và giảm nguy cơ tiền sản giật, hiệu quả rõ rệt ở thai phụ ăn ít canxi và thai phụ nguy cơ cao, nhưng cần thận trọng vì khả năng ảnh hưởng của nghiên cứu nhỏ và sai số xuất bản. Tác giả kết luận bổ sung canxi có lợi trong dự phòng tiền sản giật, đặc biệt khi khẩu phần canxi thấp.

16. **Tita et al.** "Treatment for Mild Chronic Hypertension during Pregnancy." *New England Journal of Medicine*, 2022. PMID: 35363951. [DATA VERIFIED]
&emsp;Thử nghiệm ngẫu nhiên, mở nhãn, đa trung tâm, so sánh điều trị tích cực tăng huyết áp mạn nhẹ trong thai kỳ với không điều trị trừ khi huyết áp nặng, trên thai phụ đơn thai trước 23 tuần. Nhóm điều trị dùng thuốc hạ huyết áp an toàn trong thai kỳ để đạt mục tiêu huyết áp dưới ngưỡng điều trị tích cực, nhóm chứng chỉ điều trị khi huyết áp tăng nặng. Kết quả cho thấy biến cố gộp gồm tiền sản giật nặng, sinh non có chỉ định, bong nhau và tử vong thai nhi hay sơ sinh xảy ra ít hơn ở nhóm điều trị tích cực, mà không tăng nguy cơ thai nhỏ so với tuổi thai. Tác giả kết luận điều trị tăng huyết áp mạn nhẹ tới mục tiêu huyết áp thấp hơn cho kết cục thai kỳ tốt hơn.

17. **Altman et al.** "Do women with pre-eclampsia, and their babies, benefit from magnesium sulphate? The Magpie Trial: a randomised placebo-controlled trial." *The Lancet*, 2002. PMID: 12057549. [DATA VERIFIED]
&emsp;Thử nghiệm ngẫu nhiên, có đối chứng giả dược, thực hiện tại hàng chục quốc gia, gồm số lượng rất lớn thai phụ tiền sản giật chưa sinh hoặc mới sinh trong ngày, có tăng huyết áp kèm protein niệu và chưa rõ có nên dùng magnesium sulfate hay không. Thai phụ được phân ngẫu nhiên vào nhóm magnesium sulfate hoặc nhóm giả dược, theo dõi tới khi ra viện sau sinh. Kết quả cho thấy magnesium sulfate giảm hơn một nửa nguy cơ sản giật và có xu hướng giảm tử vong mẹ, không làm tăng rõ rệt nguy cơ tử vong trẻ sơ sinh, dù tác dụng phụ gặp nhiều hơn ở nhóm dùng thuốc. Tác giả kết luận magnesium sulfate làm giảm một nửa nguy cơ sản giật và có thể giảm tử vong mẹ, không có tác hại đáng kể ngắn hạn cho mẹ và con.

18. **Wu et al.** "Preeclampsia and Future Cardiovascular Health: A Systematic Review and Meta-Analysis." *Circulation: Cardiovascular Quality and Outcomes*, 2017. PMID: 28228456. [DATA VERIFIED]
&emsp;Tổng quan hệ thống và phân tích gộp, đánh giá nguy cơ bệnh tim mạch trong tương lai sau tiền sản giật, gồm hàng chục nghiên cứu với số lượng rất lớn thai phụ, trong đó có rất nhiều thai phụ từng bị tiền sản giật. Kết quả cho thấy tiền sản giật liên quan độc lập với tăng nguy cơ suy tim, bệnh mạch vành, tử vong tim mạch và đột quỵ trong tương lai, và mối liên quan vẫn còn sau khi hiệu chỉnh tuổi, chỉ số khối cơ thể và đái tháo đường. Tác giả kết luận tiền sản giật làm tăng gấp nhiều lần nguy cơ suy tim và tăng gấp đôi nguy cơ bệnh mạch vành, đột quỵ và tử vong tim mạch, vì vậy cần theo dõi yếu tố nguy cơ tim mạch suốt đời ở thai phụ từng bị tiền sản giật.

19. **Bartsch et al.** "Clinical risk factors for pre-eclampsia determined in early pregnancy: systematic review and meta-analysis of large cohort studies." *BMJ*, 2016. PMID: 27094586. [DATA VERIFIED]
&emsp;Tổng quan hệ thống và phân tích gộp các nghiên cứu đoàn hệ lớn, nhằm lập danh sách thực hành các yếu tố nguy cơ lâm sàng có thể đánh giá trước 16 tuần thai để ước tính nguy cơ tiền sản giật, gồm hàng chục nghiên cứu với số lượng thai kỳ rất lớn. Kết quả cho thấy hầu hết yếu tố nguy cơ đều làm tăng nguy cơ tiền sản giật, trong đó hội chứng antiphospholipid có tỉ lệ tiền sản giật cao nhất, tiền sử tiền sản giật có nguy cơ tương đối cao nhất, tiếp theo là tăng huyết áp mạn, đái tháo đường trước thai, chỉ số khối cơ thể cao và thụ tinh trong ống nghiệm. Tác giả kết luận các yếu tố nguy cơ lâm sàng thực hành này có thể giúp xác định thai phụ nguy cơ cao và hướng dẫn dùng aspirin dự phòng.

20. **Rolnik et al.** "ASPRE trial: effects of aspirin on mean arterial blood pressure and uterine artery pulsatility index trajectories in pregnancy." *Ultrasound in Obstetrics and Gynecology*, 2023. PMID: 37058400. [DATA VERIFIED]
&emsp;Phân tích phụ dọc của thử nghiệm ASPRE, xem xét tác dụng của aspirin lên quỹ đạo huyết áp động mạch trung bình và chỉ số xung động mạch tử cung trong thai kỳ, với đo lặp lại nhiều lần từ đầu thai kỳ tới gần cuối thai kỳ. Kết quả cho thấy quỹ đạo huyết áp động mạch trung bình không khác nhau giữa nhóm aspirin và nhóm giả dược, trong khi quỹ đạo chỉ số xung động mạch tử cung giảm dốc hơn rõ rệt ở nhóm aspirin, đặc biệt trước 20 tuần thai. Tác giả kết luận aspirin không ảnh hưởng huyết áp động mạch trung bình nhưng làm giảm chỉ số xung động mạch tử cung, nhất là trước 20 tuần.

21. **Rolnik et al.** "Aspirin for evidence-based preeclampsia prevention trial: effects of aspirin on maternal serum pregnancy-associated plasma protein A and placental growth factor trajectories in pregnancy." *American Journal of Obstetrics and Gynecology*, 2024. PMID: 38151219. [DATA VERIFIED]
&emsp;Phân tích phụ dọc của thử nghiệm ASPRE, xem xét tác dụng của aspirin lên quỹ đạo PAPP-A và PlGF huyết thanh mẹ trong thai kỳ, với đo lặp lại nhiều lần từ đầu thai kỳ tới gần cuối thai kỳ. Kết quả cho thấy giá trị thô của PAPP-A tăng dần theo thời gian và PlGF tăng tới khoảng 32 tuần rồi giảm, nhưng quỹ đạo bội số trung vị của cả hai dấu ấn đều không khác nhau đáng kể giữa nhóm aspirin và nhóm giả dược. Tác giả kết luận aspirin liều cao không có tác dụng đáng kể lên quỹ đạo PAPP-A hay PlGF trong thai kỳ so với giả dược.

22. **Rolnik et al.** "Aspirin, Birthweight, and Large-For-Gestational-Age Neonates: A Secondary Analysis of the ASPRE Trial." *BJOG: An International Journal of Obstetrics and Gynaecology*, 2025. PMID: 40590060. [FULL TEXT VERIFIED]
&emsp;Phân tích phụ của thử nghiệm ASPRE, xem xét tác dụng của aspirin lên phân bố cân nặng lúc sinh và tỉ lệ trẻ lớn so với tuổi thai, trên thai phụ nguy cơ cao tiền sản giật sinh non có con sống. Kết quả cho thấy aspirin làm dịch chuyển phân bố cân nặng lúc sinh từ nhóm cân nặng thấp sang nhóm cân nặng trung bình, mà không làm tăng tỉ lệ trẻ lớn so với tuổi thai. Phân tích cũng cho thấy tương tác đáng kể giữa điều trị và đái tháo đường từ trước, gợi ý ở thai phụ đái tháo đường aspirin có thể liên quan tăng tỉ lệ trẻ lớn so với tuổi thai, cần nghiên cứu thêm. Tác giả kết luận aspirin làm tăng cân nặng lúc sinh mà không tăng tỉ lệ trẻ lớn so với tuổi thai.

23. **Henderson et al.** "Aspirin Use to Prevent Preeclampsia and Related Morbidity and Mortality: US Preventive Services Task Force Recommendation Statement." *JAMA*, 2021. PMID: 34581729. [DATA VERIFIED]
&emsp;Khuyến cáo của Lực lượng Đặc nhiệm Dịch vụ Dự phòng Hoa Kỳ, cập nhật khuyến cáo trước đó về dùng aspirin liều thấp dự phòng tiền sản giật, dựa trên tổng quan hệ thống về hiệu quả aspirin. Tài liệu mô tả tiền sản giật là vấn đề sức khỏe nghiêm trọng, gặp ở một phần nhỏ thai kỳ tại Hoa Kỳ, gây ra một phần đáng kể sinh non và sinh non có chỉ định, với chênh lệch chủng tộc rõ rệt. Lực lượng kết luận có lợi ích ròng đáng kể của aspirin liều thấp hàng ngày trong việc giảm tiền sản giật, sinh non, thai nhỏ và tử vong chu sinh ở thai phụ nguy cơ cao, và khuyến cáo dùng aspirin liều thấp sau 12 tuần thai cho nhóm nguy cơ cao.

24. **American College of Obstetricians and Gynecologists.** "Gestational Hypertension and Preeclampsia: ACOG Practice Bulletin, Number 222." *Obstetrics and Gynecology*, 2020. PMID: 32443079. [GUIDELINE VERIFIED]
&emsp;Hướng dẫn thực hành của Hội Sản phụ khoa Hoa Kỳ về tăng huyết áp thai kỳ và tiền sản giật, thay thế hướng dẫn trước đó, trình bày định nghĩa, tiêu chí chẩn đoán và khuyến cáo quản lý. Tài liệu mô tả gánh nặng toàn cầu của rối loạn tăng huyết áp thai kỳ, tỉ lệ tiền sản giật tăng theo thời gian tại Hoa Kỳ và chi phí y tế lớn của biến chứng này. Hướng dẫn khuyến cáo aspirin liều thấp cho thai phụ nguy cơ cao, magnesium sulfate dự phòng co giật ở thai phụ nặng, và các mốc thời điểm sinh theo mức độ nặng của bệnh.

25. **American College of Obstetricians and Gynecologists.** "ACOG Practice Bulletin No. 203: Chronic Hypertension in Pregnancy." *Obstetrics and Gynecology*, 2019. PMID: 30575676. [GUIDELINE VERIFIED]
&emsp;Hướng dẫn thực hành của Hội Sản phụ khoa Hoa Kỳ về tăng huyết áp mạn trong thai kỳ, nhằm làm rõ tiêu chí định nghĩa và chẩn đoán, xem xét tác động qua lại giữa tăng huyết áp mạn và thai kỳ, và đánh giá các lựa chọn quản lý. Tài liệu mô tả tăng huyết áp mạn gặp ở một phần nhỏ thai phụ nhưng tỉ lệ tăng nhanh theo thời gian, chủ yếu do béo phì và tuổi mẹ tăng, và có thể gây bệnh tật đáng kể cho mẹ, thai và trẻ sơ sinh. Hướng dẫn đưa ra khuyến cáo thực hành tốt nhất dựa trên nghiên cứu mới và cân nhắc sinh lý bệnh cùng dược lý.

26. **Brown et al.** "Hypertensive Disorders of Pregnancy: ISSHP Classification, Diagnosis, and Management Recommendations for International Practice." *Hypertension*, 2018. PMID: 29899139. [FETCHED]
&emsp;Tài liệu đồng thuận quốc tế của Hội Quốc tế về Nghiên cứu Tăng huyết áp Thai kỳ, trình bày phân loại, chẩn đoán và khuyến cáo quản lý rối loạn tăng huyết áp thai kỳ cho thực hành quốc tế. Tài liệu này là nguồn của định nghĩa tiền sản giật được dùng rộng rãi, trong đó protein niệu không còn là tiêu chí bắt buộc mà có thể thay bằng bằng chứng rối loạn chức năng cơ quan mẹ hoặc rối loạn chức năng nhau thai–tử cung. Tài liệu không có tóm tắt trên PubMed, vì vậy tóm tắt tại đây chỉ dựa trên tiêu đề, tạp chí và loại tài liệu đã đối chiếu, không dựa trên số liệu trong tóm tắt.

27. **Park et al.** "Management of Women With Acquired Cardiovascular Disease From Pre-Conception Through Pregnancy and Postpartum: JACC Focus Seminar 3/5." *Journal of the American College of Cardiology*, 2021. PMID: 33832606. [ABSTRACT VERIFIED]
&emsp;Bài tổng quan hướng dẫn thực hành của Hội Tim mạch Hoa Kỳ về quản lý thai phụ có bệnh tim mạch mắc phải từ trước thụ thai qua thai kỳ tới sau sinh. Tài liệu trình bày cách quản lý toàn diện các bệnh tim mạch mắc phải trong thai kỳ, trong đó có bảng liều các thuốc hạ huyết áp dùng được trong thai kỳ với liều khởi đầu, cách tăng liều và liều tối đa, cùng phác đồ xử trí tăng huyết áp nặng cấp cứu. Bài này là nguồn đối chiếu cho bảng liều labetalol, nifedipine và methyldopa trong bài giảng, đã kiểm chứng trực tiếp trên bảng liều toàn văn của bài.
