# F3 Claim Ledger — OB-58
| PMID | Nguồn | Nhãn trong bài | Trạng thái |
|---|---|---|---|
| 22914421 | Practice bulletin no. 128: diagnosis of abnormal uterine bleeding in reproductive-aged wom (Obstetrics and gynecology, 2012) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 81 ký tự |
| 27661651 | Practice Bulletin No. 168: Cervical Cancer Screening and Prevention. (Obstetrics and gynecology, 2016) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1889 ký tự |
| 30247363 | ACOG Committee Opinion No. 754: The Utility of and Indications for Routine Pelvic Examinat (Obstetrics and gynecology, 2018) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1935 ký tự |
| 30297322 | Single-dose versus 7-day-dose metronidazole for the treatment of trichomoniasis in women:  (The Lancet. Infectious diseases, 2018) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 2701 ký tự |
| 31856123 | Vaginitis in Nonpregnant Patients: ACOG Practice Bulletin, Number 215. (Obstetrics and gynecology, 2020) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1191 ký tự |
| 34292926 | Sexually Transmitted Infections Treatment Guidelines, 2021. (MMWR. Recommendations and reports : Morbidity and mortality weekly report. Recommendations and reports, 2021) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1210 ký tự |
| 35416973 | Diagnosis and Management of Trichomonas vaginalis: Summary of Evidence Reviewed for the 20 (Clinical infectious diseases : an official publication of the Infectious Diseases Society of America, 2022) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1793 ký tự |
| 40043236 | Male-Partner Treatment to Prevent Recurrence of Bacterial Vaginosis (New England Journal of Medicine, 2025) | ABSTRACT VERIFIED | Bundle raw NCBI mới vòng Bot G, abstract StepUp |
| Guideline không PMID (RCOG/CDC liều/PCOS chi tiết) | Trang guideline chính thức đã đọc tóm tắt | [NGOÀI ABSTRACT] tại chỗ dạy số/liều | WARN/giới hạn ghi §13 + HANDOFF |

## Sửa Bot G 2026-12-29
Hạ nhãn quá mức chẩn đoán viêm âm đạo chi tiết, điều trị bạn tình/xét nghiệm lại CDC, phác đồ BV/viêm cổ tử cung và tầm soát cổ tử cung; bổ Amsel 3/4, pH >4,5, KOH 10%, clue cell >20%, kiêng quan hệ 7 ngày; §13 liệt kê 3 WARN + bảng R0/R1 liều CDC.
Gate lại: citation_audit exit 0, 17 citation, 0 BLOCK, 3 WARN: #6 PMID 30297322 numeric_full_text; #7 PMID 35416973 numeric_full_text; #8 PMID 30247363 numeric_full_text (đã liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 0 WARN.

## Sửa vòng Bot G mới 2026-12-29
Vòng Bot G mới StepUp/liều nam/ảnh pH: thêm StepUp NEJM 2025 (PMID 40043236, ABSTRACT VERIFIED, bundle+raw mới) metronidazole 400 mg uống 2 lần/ngày + clindamycin cream 2% bôi dương vật 2 lần/ngày 7 ngày cho bạn tình nam, tái phát 35% so 63%, đối chiếu CDC 2021 không khuyến cáo thường quy, không suy rộng ngoài cặp một vợ một chồng; bổ liều CDC bạn tình nam trichomonas/chlamydia/lậu/EPT và khoảng 60 ngày/kiêng 7 ngày, mọi liều NGOÀI ABSTRACT; caption ảnh pH sửa theo soi mắt: thang in 7-14, vùng dưới 7 không hiện, không suy số người bệnh, không dùng ảnh chốt ngưỡng 4,5.
Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN: #6 PMID 40043236 numeric_full_text; #7 PMID 30297322 numeric_full_text; #8 PMID 35416973 numeric_full_text; #9 PMID 30247363 numeric_full_text (liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 0 WARN.

## Sửa P1 vòng Bot G 2026-12-29
Sửa P1 Bot G thay ảnh pH: xóa ảnh thang 7-14 không thấy vùng 4,5, thay bảng màu giấy pH âm đạo thang hẹp 4,5-7,5 UCSF/Zuckerberg San Francisco General Hospital đặt đúng §3.3 pH/Amsel, caption chép mốc 4.5-7.5 và màu, ghi thang bắt đầu 4,5, pH bình thường 3,8-4,5 và ngưỡng Amsel trên 4,5 theo CDC; đã tìm CDC PHIL/ASCCP nhưng không thấy ảnh que pH phù hợp, ảnh là fallback đại học/bệnh viện và §13 ghi rõ giới hạn này.
Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN: #6 PMID 40043236 numeric_full_text; #7 PMID 30297322 numeric_full_text; #8 PMID 35416973 numeric_full_text; #9 PMID 30247363 numeric_full_text (liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 0 WARN.

## Cập nhật vòng P1 Bot G 2026-12-29 (sửa sâu, chưa push/stage/APKG)
- 51 nhãn (gỡ lặp, giữ liều §8/§13), BV tái phát/Candida nặng-tái phát-thai/trichomonas/chlamydia-lậu bạn tình-test of cure chốt, caption pH màu và Gram lậu sửa, case diễn tiến.
- Ảnh: SOURCES.md mở rộng từng file (nguồn/loại nguồn/nội dung soi mắt khớp caption), hiệp hội ưu tiên, fallback ghi rõ.
- Gate: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN (#6 StepUp, #7/#8 trichomonas, #9 ACOG khám chậu, đều numeric_full_text), §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS 0 FAIL 1 WARN caption pH dài.
- Bài 11796 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 tồn Bot G 0/4 tự audit 2026-12-30
- Bundle khớp: PMID trong bài = record evidence_bundle.json = raw/pubmed_*.xml, SHA256 raw khớp bundle; không thêm PMID ngoài bundle vào bài.
- Nguồn không PMID trong §14 (nhãn NGOÀI ABSTRACT tại chỗ dạy và tại §14): CDC doxy-PEP guideline MMWR DOI 10.15585/mmwr.rr7302a1.
- Đóng P1: caption 7/8 vỡ markdown do nhãn trong alt đã chuyển nhãn ra sau link, caption 8/8 nhãn, bảng 8 hàng bổ nhãn, hàng §13 Candida nặng ô nguồn rỗng/trùng đã sửa thành đúng 3 cột CDC 2021, hàng R0 bạn tình nữ chuyển R1, §14 bổ số hiệu ACOG 215/168/754/128 và DOI/tác giả guideline doxy-PEP, bỏ dòng trống trước mục 9.
- Gate: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infect Dis, 8 Kissinger Clin Infect Dis, 9 ACOG Committee Opinion khám chậu, đều numeric_full_text; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN.

## Cập nhật vòng sửa Bot G P1 2026-12-30 (chưa push/stage/APKG)
- Bổ tầm soát chlamydia/lậu hằng năm người nữ hoạt động tình dục dưới 25 tuổi và nguy cơ tăng từ 25 tuổi; doxy-PEP PMID 38833414 vào thân bài, §14, raw và bundle; caption 05 sửa dịch trắng vàng góc dưới phải, lỗ ngoài không rõ, ảnh tĩnh không chứng minh dễ chảy máu; thêm heading bạn tình nữ; Mycoplasma genitalium bổ kháng macrolide và phác đồ hai giai đoạn; disclosure Clinical Infectious Diseases Q3 tạm IF 1,5 chưa đối chiếu JCR/SJR, không xóa WARN; §14 bổ năm/số hiệu. Ảnh giữ 8 gồm CDC/UCSF bệnh viện và fallback theo SOURCES.
- Nhãn định tính rà tại thân bài, tips, bảng, checklist, caption, đáp án và §13; tổng 135 nhãn ngoài abstract, 20 nhãn abstract verified. Caption 0 rỗng, 8 ảnh trong bài khớp 8 file và images/SOURCES.md.
- WARN citation audit: 5 WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infectious Diseases, 8 Kissinger Clinical Infectious Diseases, 9 ACOG Obstetrics and Gynecology, 12 Bachmann MMWR, đều numeric_full_text; §13 liệt kê đúng occurrence, không ghi số PMID trong §13.
- Gate: citation_audit exit 0, 22 occurrence, 0 BLOCK, 5 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 12797 từ, bundle 9 record. Không push, không stage, không APKG. Chờ Bot G duyệt lại, chưa tuyên bố push được.
