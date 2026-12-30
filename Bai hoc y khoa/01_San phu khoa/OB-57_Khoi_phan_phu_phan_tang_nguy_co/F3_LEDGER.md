# F3 Claim Ledger — OB-57
| PMID | Nguồn | Nhãn trong bài | Trạng thái |
|---|---|---|---|
| 2223684 | A risk of malignancy index incorporating CA 125, ultrasound and menopausal status for the  (British journal of obstetrics and gynaecology, 1990) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1220 ký tự |
| 25320247 | Evaluating the risk of ovarian cancer before surgery using the ADNEX model to differentiat (BMJ (Clinical research ed.), 2014) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 2017 ký tự |
| 27776072 | Practice Bulletin No. 174: Evaluation and Management of Adnexal Masses. (Obstetrics and gynecology, 2016) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 984 ký tự |
| 30419112 | Evaluating an Asymptomatic Adnexal Cyst Found on Pelvic Ultrasonography. (JAMA internal medicine, 2019) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 81 ký tự |
| 31348225 | Adnexal Torsion in Adolescents: ACOG Committee Opinion No, 783. (Obstetrics and gynecology, 2019) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1917 ký tự |
| 31687921 | O-RADS US Risk Stratification and Management System: A Consensus Guideline from the ACR Ov (Radiology, 2020) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1941 ký tự |
| 32080051 | Chronic Pelvic Pain: ACOG Practice Bulletin, Number 218. (Obstetrics and gynecology, 2020) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 1203 ký tự |
| 35350465 | ESHRE guideline: endometriosis. (Human reproduction open, 2022) | ABSTRACT VERIFIED hoặc NGOÀI ABSTRACT theo dòng trích | Bundle raw NCBI, abstract 7179 ký tự |
| Guideline không PMID (RCOG/CDC liều/PCOS chi tiết) | Trang guideline chính thức đã đọc tóm tắt | [NGOÀI ABSTRACT] tại chỗ dạy số/liều | WARN/giới hạn ghi §13 + HANDOFF |

## Sửa Bot G 2026-12-29
Hạ nhãn quá mức ACOG đánh giá, RMI dùng ở nhiều nơi, ESHRE u lạc nội mạc, ACOG đau chậu; bổ O-RADS %, RMI công thức/ngưỡng 200 và 250, CA125 35, RCOG >3-5 cm và >5 cm; mọi chỗ nang đơn giản ≤3 cm sau mãn kinh thêm không triệu chứng, một bên, một khoang; §13 liệt kê 1 WARN + bảng R0/R1.
Gate lại: citation_audit exit 0, 20 citation, 0 BLOCK, 1 WARN: #3 PMID 31687921 numeric_full_text (mốc % O-RADS ngoài abstract, đã liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 1 WARN (caption thuật toán RCOG dài do chép số in trên ảnh).

## Sửa vòng Bot G mới 2026-12-29
Vòng Bot G mới nhánh RMI/RCOG GTG34 (toàn văn bản 2016, cập nhật nhỏ 2025, NGOÀI ABSTRACT): RMI I từ 200 đi CT bụng/chậu + hội đồng ung thư bất kể hình thái; RMI I dưới 200 chỉ bảo tồn khi đồng thời không triệu chứng + đơn giản + lớn hơn 3 cm đến 5 cm + một khoang + một bên + CA125 bình thường, đánh giá lại 4-6 tháng, cân nhắc dừng sau 1 năm; bất kỳ đặc điểm có triệu chứng/không đơn giản/lớn hơn 5 cm/nhiều khoang/hai bên khi RMI I dưới 200 chỉ rời bảo tồn cân nhắc cắt phần phụ, không tự động CT/MDT; nang đơn giản một bên một khoang không triệu chứng từ 3 cm trở xuống không theo dõi thường quy (điều kiện không triệu chứng ở văn bản cập nhật, hộp thuật toán không in); công thức U/M/CA125 và ngưỡng 200 so 250 tách rõ. Caption RCOG chép đúng nhánh và nguồn hiệp hội.
Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN: #3 PMID 31687921 numeric_full_text (mốc % O-RADS ngoài abstract, liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 1 WARN (caption thuật toán RCOG dài).

## Sửa P1 vòng Bot G 2026-12-29
Sửa P1 Bot G tiền mãn kinh số: §4.2/§5.2/phác đồ 1/case 1/bảng tra chốt RCOG GTG62 toàn văn cho nang đơn giản không triệu chứng nhìn đủ nang (dưới 5 cm không theo dõi thường quy, thoái triển trong 3 chu kỳ; 5-7 cm siêu âm hằng năm; trên 7 cm cân nhắc MRI/phẫu thuật), CA125 không cần khi siêu âm rõ nang đơn giản, trên 200 units/mL thảo luận ung thư phụ khoa, dấu ấn tế bào mầm dưới 40 tuổi khối phức tạp; ACOG 174 toàn văn nang đơn giản tới 10 cm trên TVUS người giàu kinh nghiệm có thể theo dõi hình ảnh lặp lại, trên 10 cm/nhú/đặc/cổ trướng/Doppler cao là cờ lo ngại, không chốt khoảng lặp lại duy nhất và không thay mốc RCOG; điều kiện rời theo dõi và u quái không ngưỡng mổ cứng 5-6 cm; mọi số NGOÀI ABSTRACT tại chỗ, §13 thêm R1 tiền mãn kinh.
Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN: #3 PMID 31687921 numeric_full_text (mốc % O-RADS ngoài abstract, liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 1 WARN (caption thuật toán RCOG dài).

## Cập nhật vòng P1 Bot G 2026-12-29 (sửa sâu, chưa push/stage/APKG)
- 48 nhãn (từ 63), O-RADS xử trí/nang xuất huyết/u lạc nội mạc trước ART/thanh thiếu niên/thai kỳ/quanh mãn kinh bổ, bảng 4 cột sửa 3 cột, §8 quyết định, caption nang đã cắt sửa không còn dịch.
- Ảnh: SOURCES.md mở rộng từng file (nguồn/loại nguồn/nội dung soi mắt khớp caption), hiệp hội ưu tiên, fallback ghi rõ.
- Gate: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN (#3 O-RADS numeric_full_text), §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS 0 FAIL 1 WARN caption thuật toán RCOG dài.
- Bài 13657 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 tồn Bot G 0/4 tự audit 2026-12-30
- Bundle khớp: PMID trong bài = record evidence_bundle.json = raw/pubmed_*.xml, SHA256 raw khớp bundle; không thêm PMID ngoài bundle vào bài.
- Nguồn không PMID trong §14 (nhãn NGOÀI ABSTRACT tại chỗ dạy và tại §14): RCOG Green-top Guideline 62; RCOG Green-top Guideline 34 cập nhật nang đơn giản nhỏ; ESMO-ESGO consensus ovarian cancer (Annals of Oncology/Int J Gynecol Cancer).
- Đóng P1: caption thuật toán RCOG vỡ markdown do nhãn trong alt đã chuyển nhãn ra sau link, caption 6/6 nhãn, bảng 10 hàng bổ nhãn, ESHRE hạ ABSTRACT VERIFIED xuống NGOÀI ABSTRACT khớp §14, ESGO/ESMO bổ nhãn tại claim và bổ mục §14, hàng R0 thai kỳ/thanh thiếu niên chuyển R1, §14 bổ số hiệu ACOG 174/783/218, tác giả Levine, tóm tắt RMI bỏ chữ số.
- Gate: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN occurrence 3 Andreotti Radiology numeric_full_text; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN.

## Cập nhật vòng sửa Bot G P1 2026-12-30 (chưa push/stage/APKG)
- Nang đơn giản 4 cm tiền mãn kinh không triệu chứng và nhìn đủ nang sửa thành không theo dõi thường quy theo RCOG GTG62; §5.7 bổ tế bào học phúc mạc trước thao tác, thám sát ổ bụng, cắt mạc nối dưới đại tràng, sinh thiết phúc mạc, hạch chọn lọc và ruột thừa chọn lọc; ESGO-ESMO-ESP Ledermann 2024 PMID 38307807 vào thân bài, §13, §14 và bundle; thêm ảnh siêu âm nhú phần đặc ác tính PMC; §14 bổ năm/số hiệu ACOG 174/783/218, RCOG GTG62 2011, GTG34 2016 cập nhật cuối 2025; disclosure JAMA Internal Medicine Q3 tạm IF 1,5 chưa đối chiếu JCR/SJR. Ảnh 7 gồm RCOG 1, fallback 6.
- Nhãn định tính rà tại thân bài, tips, bảng, checklist, caption, đáp án và §13; tổng 142 nhãn ngoài abstract, 20 nhãn abstract verified. Caption 0 rỗng, 7 ảnh trong bài khớp 7 file và images/SOURCES.md.
- WARN citation audit: 1 WARN occurrence 3 Andreotti Radiology numeric_full_text; §13 liệt kê đúng occurrence, không ghi số PMID trong §13.
- Gate: citation_audit exit 0, 24 occurrence, 0 BLOCK, 1 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 14444 từ, bundle 9 record. Không push, không stage, không APKG. Chờ Bot G duyệt lại, chưa tuyên bố push được.
