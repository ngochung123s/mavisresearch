# HANDOFF OB-59 — Đợt 2 SAN, sửa P1 vòng Bot G, chưa push, không stage/APKG
Bài: OB-59_Vo_kinh_va_PCOS.md (13892 từ, §§0-14)
Sửa P1 Bot G vô kinh/PCOS chốt liều/mốc/nhãn: §3.5 huyết áp hằng năm, lipid khi chẩn đoán, sàng lọc trầm cảm/lo âu khi chẩn đoán rồi theo nguy cơ, OSA cần nghiên cứu giấc ngủ; §5.2 ethinylestradiol 20-30 microgram, cyproterone 35 microgram tuyến hai, kháng androgen chỉ sau tối thiểu 6 tháng COCP/thẩm mỹ kèm tránh thai hiệu quả, spironolactone 25-100 mg/ngày và cảnh báo cyproterone từ 10 mg/độc gan; §5.3 metformin tăng 500 mg mỗi 1-2 tuần, tối đa 2,5 g/ngày người lớn và 2 g/ngày thanh thiếu niên, B12; §5.4 letrozole 2,5-7,5 mg và clomiphene 50-150 mg trong 5 ngày từ ngày 3 theo PPCOS II toàn văn, guideline PCOS 2023 không tự chốt liều; §5.5 cabergoline nhãn 0,25 mg 2 lần/tuần tăng cách ít nhất 4 tuần tối đa 1 mg 2 lần/tuần + siêu âm tim, FHA DXA từ 6 tháng/không COCP ra kinh giả/BMI 18,5 khi kích thích phóng noãn, POI estradiol ít nhất 2 mg uống hoặc 100 microgram qua da đến tuổi mãn kinh tự nhiên, DXA/karyotype/FMR1/21-hydroxylase; §8 bảng liều và §13 R0/R1 đồng bộ, R0 còn levothyroxine/acid folic mg/estradiol FHA/progestogen kèm HRT; bundle+raw thêm PPCOS PMID 25006718.
Ảnh: 6 ảnh: hiệp hội 2 (RCOG 1, ESHRE 1), Wikimedia Commons/PMC 4; caption nguồn đầy đủ, 0 caption rỗng. Nguồn ở images/SOURCES.md.
Bundle: evidence_bundle.json + raw/pubmed_*.xml, ledger F3_LEDGER.md, plan F3_PLAN.md.
Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN: #8 PMID 39660328 specific claim cần verify full text; #9 PMID 39660328 specific claim cần verify full text; #20 PMID 25006718 numeric_full_text (liều PPCOS II đối chiếu toàn văn, liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 0 WARN.
Giới hạn: chi tiết ngoài abstract gắn [NGOÀI ABSTRACT] tại chỗ và §13; Bot G chưa push; không stage/push/APKG.

## Cập nhật vòng P1 Bot G 2026-12-29 (sửa sâu, chưa push/stage/APKG)
- 82 nhãn [NGOÀI ABSTRACT] (từ 112), POI/PCOS thanh thiếu niên/tăng prolactin/FHA/kích thích phóng noãn chốt R0/R1, §8 bổ hàng thuốc, 4 case diễn tiến, caption ESHRE sửa khoảng 6 cấu trúc nhìn thấy.
- Ảnh: SOURCES.md mở rộng từng file (nguồn/loại nguồn/nội dung soi mắt khớp caption), hiệp hội ưu tiên, fallback ghi rõ.
- Gate: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN (#8/#9 POI specific claim, #20 PPCOS II numeric_full_text), §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN.
- Bài 15194 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 đối kháng 2026-12-29 (Bot G 0/4, sửa tiếp, chưa push/stage/APKG)
- nhánh GLP-1 và thuốc chống béo phì kèm tránh thai và dừng trước thai, inositol không chốt liều, nguy cơ thai kỳ PCOS và tối ưu trước thai; SOURCES bổ sung URL RCOG, ESHRE và Commons khớp SHA1.
- Nhãn ngoài abstract bỏ lặp trong bảng R0 và R1 ở §13, giữ gắn tại chỗ trong thân bài; §13 liệt kê đúng WARN occurrence, không ghi PMID.
- Gate lại bằng bản custom-skills: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN occurrence 8, 9, 20; depth disease PASS; pre-delivery PASS. Bài 15615 từ.
- Vướng thật còn lại: một số ảnh fallback đã resize hoặc crop nên URL gốc chưa truy được, đã ghi rõ trong images/SOURCES.md, không bịa URL; hiệp hội không có ảnh tương đương dùng được cho các điểm dạy đó.


## Cập nhật vòng P1 Bot G 0/4 sửa bảng §13 và padding 2026-12-29 (chưa push/stage/APKG)
- Bảng §13: hàng R0 GLP-1 và inositol bị tách đã gộp vào bảng R0/R1, ô nguồn vô kinh thứ phát điền ASRM, dọn dấu phẩy treo và câu nguồn PPCOS II; render §13 đúng 1 bảng 22 hàng, mọi bảng tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi.
- Padding: §11.5 bỏ 30 bullet filler thay mẫu ghi hồ sơ riêng vô kinh và PCOS 11 mục; §11.6 thay 9 câu rà soát riêng trục nội tiết, nội mạc, xương, tránh thai; §11.7 xóa bullet lặp bảng, thay hướng dẫn hàng chồng nhau thai, nam hóa, thiếu năng lượng, thuốc chống béo phì.
- Liều: cabergoline đối chiếu nhãn FDA và DailyMed hiện hành, khởi đầu, khoảng tăng, trần và siêu âm tim khớp bài. Ảnh hiệp hội: URL RCOG PCOS và toàn văn guideline PCOS ESHRE trên PMC kiểm tra HTTP 200.
- Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN occurrence 8, 9, 20, §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS. Bài 15186 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 đối kháng mới 2026-12-29 (Bot G 0/4, chưa push/stage/APKG)
- Nhánh thiếu: vi u/u lớn tiết prolactin mốc 10 mm, thị trường, trục tuyến yên, xuất huyết tuyến yên + hàng R1 §13; sửa wording đầu dò tần số từ 8 MHz trở lên. Nhãn §8 gộp 15 nhãn hàng thành 1 nhãn toàn bảng, tổng nhãn 59. Bảng render 6 bảng tối đa 3 cột, 0 ô rỗng. SOURCES: bỏ đoạn boilerplate sai (cả 6 ảnh đều có URL, 6 URL HTTP 200, 2 ảnh hiệp hội là crop). Gate: citation exit 0, 29 occurrence, 0 BLOCK, 3 WARN occurrence 8, 9, 20; depth PASS; pre PASS 0 WARN. Bài 15318 từ.
- Vướng thật còn lại ghi trong images/SOURCES.md từng bài, không bịa URL ảnh fallback đã resize/crop. Không push, không stage, không APKG.

## Cập nhật vòng sửa dứt điểm P1 Bot G 0/4 ngày 30/12/2026 (chưa push/stage/APKG)
- 6 ảnh đều có URL; hiệp hội RCOG và ESHRE, fallback Commons/PMC 4. Nhãn ô dù §1.1, §3.5, §5.2 đến §5.7 và case 1; xóa dòng OGTT 75 g trùng; nhánh thuốc chống béo phì đánh số 5.6; xóa bảng §11.7, checklist gộp 19 bullet. WARN occurrence 8 và 9 Panay Human Reproduction Open specific claim FSH, occurrence 20 Legro NEJM numeric_full_text.
- Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 15099 từ.
- Bảng render tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi; caption ảnh 0 rỗng; SOURCES.md có URL cho mọi ảnh. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật nhãn tại chỗ thay ô dù 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Bỏ toàn bộ nhãn ô dù đầu mục/toàn bảng/case/bảng tra; gắn [NGOÀI ABSTRACT] tại chỗ từng câu, bullet hoặc hàng bảng dạy chính §§0-10 chứa liều, ngưỡng hoặc mốc số chưa nằm trong abstract. Tổng 55 nhãn. Không gắn câu định tính, số đo in trên ảnh, số liệu ca/ví dụ minh họa và tóm tắt lặp §§11-12; §13 ghi rõ phạm vi này, WARN liệt kê đúng occurrence, không ghi PMID trong §13.
- Chi tiết: 3 WARN occurrence 8 và 9 Panay Human Reproduction Open specific claim FSH, occurrence 20 Legro NEJM numeric_full_text; mốc vô kinh/chu kỳ §1.1, tầm soát §3.5, liều/mốc §5.2 đến §5.7, 10 hàng liều/mốc §8 và mốc case 1 gắn nhãn từng câu/hàng.
- Rà P1 còn lại: bảng tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi; caption 0 rỗng, mọi ảnh trong bài có file và SOURCES.md có URL từng ảnh; ngưỡng trong bảng R0/R1 đều đã dạy ở thân bài kèm nhãn hoặc là hàng R0 không chốt số.
- Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 14938 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit P1 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit claim/nhánh/bảng/caption/ảnh: 5 bảng tối đa 3 cột, 0 ô rỗng; 6 ảnh soi mắt khớp caption, SOURCES.md 6 URL HTTP 200; caption ESHRE không tự đếm ngưỡng từ ảnh tĩnh.
- Đóng lỗ nhãn tại chỗ: ngưỡng 20 nang và 10 mL trong caption ESHRE gắn [NGOÀI ABSTRACT] ngay tại ngưỡng, bỏ nhãn trùng sau ảnh; câu phạm vi §13 bỏ miễn nhãn tips/tổng kết, rà tips/bảng tra/đáp án không còn liều hoặc ngưỡng lặp độc lập thiếu nhãn. Tổng 55 nhãn.
- Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN occurrence 8 và 9 Panay Human Reproduction Open specific claim, occurrence 20 Legro NEJM numeric_full_text, §13 liệt kê đúng, không PMID; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 14681 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit đối kháng P1 vòng mới 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit đối kháng vòng mới: §13 18/22 hàng gắn nhãn tại chỗ (khung 5 chu kỳ PPCOS II giữ abstract, 3 hàng R0 không chốt ngưỡng/liều không nhãn), caption chu kỳ kinh gắn nhãn cuối điểm dạy, ví dụ vô kinh 2 tháng gắn nhãn, claim letrozole/COCP đầu tay và claim nêu tên guideline PCOS 2023 gắn nhãn ở mọi lặp gồm tips, bảng tra, tổng kết và đáp án checkpoint (abstract guideline không ghi letrozole đầu tay, đã kiểm raw). Số còn không nhãn chỉ là đề ca và ví dụ theo dõi thanh thiếu niên/rậm lông 1 tháng. Tổng 86 nhãn.
- Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 14820 từ. Bảng tối đa 3 cột, 0 ô rỗng; caption 0 rỗng, mọi ảnh có file, SOURCES.md đủ URL từng ảnh. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit P1 vòng mới 3 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit nhãn tại chỗ mọi vị trí gồm §13, caption, tips, bảng tra, bảng thuốc, tổng kết và §14: 3 WARN occurrence 8 và 9 Panay Human Reproduction Open specific claim FSH, occurrence 20 Legro NEJM numeric_full_text; đóng 11 claim PMID §0-§4, AMH/COCP/inositol-metformin, 5 hàng bảng thuốc không chốt liều §8, tips AMH thanh thiếu niên và hormone thay thế, 2 caption rậm lông/gai đen, hàng PPCOS II §13 gắn nhãn tại ô claim và 9 tóm tắt §14 chưa nhãn.
- Phân loại nhãn theo abstract trong evidence_bundle: khớp abstract ghi [ABSTRACT VERIFIED], ngoài abstract ghi [NGOÀI ABSTRACT], không gắn ô dù đầu mục. Tổng 117 nhãn ngoài abstract và 13 nhãn abstract verified. Số còn không nhãn chỉ là đề ca, ví dụ minh họa, số in trên ảnh chép nguyên văn, tên gọi/năm nguồn, mục tiêu học và câu hỏi checkpoint mà đáp án đã nhãn; hàng R0 hoãn quyết định không chốt số/liều không nhãn, hàng R0 có claim đã nhãn.
- Bảng tối đa 3 cột, 0 ô rỗng, 0 hàng lệch cột; caption 0 rỗng, mọi ảnh có file, SOURCES.md đủ URL từng ảnh; lưu đồ có nhánh cấp cứu và kế hoạch A/B.
- Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 15171 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật vòng P1 tồn Bot G 0/4 tự audit 2026-12-30 (chưa push/stage/APKG)
- Tự audit nhãn mọi claim số/liều/ngưỡng/guideline, §14, bảng và caption; bundle PMID/raw khớp bài (PMID trong bài = record trong evidence_bundle.json = file raw, SHA raw khớp bundle), nguồn không PMID liệt kê riêng trong manifest và F3_LEDGER, không ghi PMID của nguồn ngoài bundle vào bài để tránh citation không có bundle.
- Đóng P1: caption 4/6 vỡ markdown do nhãn trong alt đã chuyển nhãn ra sau link, caption 6/6 nhãn, bảng 21 hàng bổ nhãn, claim guideline lipid/tâm lý/ngưng thở/letrozole/estradiol/bảng thuốc bổ nhãn, hàng R0 GLP-1/inositol chuyển R1, §14 bổ ASRM, số hiệu ACOG 194/651, GTG33 ghi rõ bản đã lưu trữ chỉ dùng mốc thực hành.
- Số còn không nhãn chỉ là đề ca/ví dụ minh họa, mục tiêu học, câu hỏi checkpoint mà đáp án đã nhãn, tên gọi/năm nguồn và hàng R0 không chốt số/không dạy claim mới; mọi hàng bảng dữ liệu ngoài R0 và mọi caption đều có nhãn tại chỗ, caption nhãn nằm sau link ảnh.
- WARN citation audit: 3 WARN occurrence 8 và 9 Panay Human Reproduction Open specific claim FSH, occurrence 20 Legro NEJM numeric_full_text.
- Gate lại: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN, §13 liệt kê đúng WARN và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 15304 từ, 6 ảnh, 150 nhãn ngoài abstract, 13 nhãn abstract verified. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật vòng sửa Bot G P1 2026-12-30 (chưa push/stage/APKG)
- PCOM sửa nang 2 đến 9 mm, FNPO từ 20, FNPS từ 10 hoặc thể tích từ 10 mL chỉ khi công nghệ cũ, hình ảnh không đủ đếm toàn bộ buồng trứng hoặc siêu âm qua bụng; cột nguồn POI §13 tách FSH trong abstract khỏi tuổi, thời gian, AMH và TSH ngoài abstract; thêm 4 ảnh mụn, rụng tóc, MRI tuyến yên, dính buồng tử cung; §14 bổ năm và số hiệu ACOG 194/651, RCOG GTG33 2014 đã lưu trữ, ASRM 2024. Ảnh 10 gồm hiệp hội 2, fallback PMC/Wikimedia 8.
- Nhãn định tính rà tại thân bài, tips, bảng, checklist, caption, đáp án và §13; tổng 161 nhãn ngoài abstract, 13 nhãn abstract verified. Caption 0 rỗng, 10 ảnh trong bài khớp 10 file và images/SOURCES.md.
- WARN citation audit: 3 WARN occurrence 8 và 9 Panay Human Reproduction Open specific claim FSH, occurrence 20 Legro NEJM numeric_full_text; §13 liệt kê đúng occurrence, không ghi số PMID trong §13.
- Gate: citation_audit exit 0, 29 occurrence, 0 BLOCK, 3 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 15845 từ, bundle 9 record. Không push, không stage, không APKG. Chờ Bot G duyệt lại, chưa tuyên bố push được.
