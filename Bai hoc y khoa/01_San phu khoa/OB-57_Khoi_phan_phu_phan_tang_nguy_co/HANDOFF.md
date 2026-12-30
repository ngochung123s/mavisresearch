# HANDOFF OB-57 — Đợt 2 SAN, sửa P1 vòng Bot G, chưa push, không stage/APKG
Bài: OB-57_Khoi_phan_phu_phan_tang_nguy_co.md (12655 từ, §§0-14)
Sửa P1 Bot G tiền mãn kinh số: §4.2/§5.2/phác đồ 1/case 1/bảng tra chốt RCOG GTG62 toàn văn cho nang đơn giản không triệu chứng nhìn đủ nang (dưới 5 cm không theo dõi thường quy, thoái triển trong 3 chu kỳ; 5-7 cm siêu âm hằng năm; trên 7 cm cân nhắc MRI/phẫu thuật), CA125 không cần khi siêu âm rõ nang đơn giản, trên 200 units/mL thảo luận ung thư phụ khoa, dấu ấn tế bào mầm dưới 40 tuổi khối phức tạp; ACOG 174 toàn văn nang đơn giản tới 10 cm trên TVUS người giàu kinh nghiệm có thể theo dõi hình ảnh lặp lại, trên 10 cm/nhú/đặc/cổ trướng/Doppler cao là cờ lo ngại, không chốt khoảng lặp lại duy nhất và không thay mốc RCOG; điều kiện rời theo dõi và u quái không ngưỡng mổ cứng 5-6 cm; mọi số NGOÀI ABSTRACT tại chỗ, §13 thêm R1 tiền mãn kinh.
Ảnh: 6 ảnh: hiệp hội 1 (RCOG thuật toán GTG34), Wikimedia Commons 5; caption nguồn đầy đủ, 0 caption rỗng. Nguồn ở images/SOURCES.md.
Bundle: evidence_bundle.json + raw/pubmed_*.xml, ledger F3_LEDGER.md, plan F3_PLAN.md.
Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN: #3 PMID 31687921 numeric_full_text (mốc % O-RADS ngoài abstract, liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 1 WARN (caption thuật toán RCOG dài).
Giới hạn: chi tiết ngoài abstract gắn [NGOÀI ABSTRACT] tại chỗ và §13; Bot G chưa push; không stage/push/APKG.

## Cập nhật vòng P1 Bot G 2026-12-29 (sửa sâu, chưa push/stage/APKG)
- 48 nhãn (từ 63), O-RADS xử trí/nang xuất huyết/u lạc nội mạc trước ART/thanh thiếu niên/thai kỳ/quanh mãn kinh bổ, bảng 4 cột sửa 3 cột, §8 quyết định, caption nang đã cắt sửa không còn dịch.
- Ảnh: SOURCES.md mở rộng từng file (nguồn/loại nguồn/nội dung soi mắt khớp caption), hiệp hội ưu tiên, fallback ghi rõ.
- Gate: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN (#3 O-RADS numeric_full_text), §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS 0 FAIL 1 WARN caption thuật toán RCOG dài.
- Bài 13657 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 đối kháng 2026-12-29 (Bot G 0/4, sửa tiếp, chưa push/stage/APKG)
- nhánh u giáp biên, bảo tồn sinh sản ESGO và ESMO, buồng trứng kích thích và nang hoàng thể thai kỳ, điểm dừng không cắt triệt để khi chưa sinh thiết tức thì và hội chẩn; SOURCES bổ sung URL RCOG và Commons khớp SHA1.
- Nhãn ngoài abstract bỏ lặp trong bảng R0 và R1 ở §13, giữ gắn tại chỗ trong thân bài; §13 liệt kê đúng WARN occurrence, không ghi PMID.
- Gate lại bằng bản custom-skills: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN occurrence 3; depth disease PASS; pre-delivery PASS. Bài 14052 từ.
- Vướng thật còn lại: một số ảnh fallback đã resize hoặc crop nên URL gốc chưa truy được, đã ghi rõ trong images/SOURCES.md, không bịa URL; hiệp hội không có ảnh tương đương dùng được cho các điểm dạy đó.


## Cập nhật vòng P1 Bot G 0/4 sửa bảng §13 và padding 2026-12-29 (chưa push/stage/APKG)
- Bảng §13: hàng R1 u giáp biên bị tách đã gộp vào bảng R0/R1, ô nguồn CA125 điền mốc RCOG, ô RMI và các dấu phẩy treo đã dọn; render §13 đúng 1 bảng 17 hàng, mọi bảng tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi.
- Padding: §11.5 bỏ 30 bullet filler thay mẫu ghi hồ sơ riêng khối phần phụ 11 mục; §11.6 thay 9 câu rà soát riêng phân tầng; §11.7 xóa 28 bullet lặp lại bảng quyết định, thay hướng dẫn hàng chồng nhau cấp cứu, nghi ác tính, bảo tồn sinh sản.
- Ảnh: caption u quái bì sửa theo soi mắt nốt hồi âm sáng gợi ý mỡ hoặc tóc, phân biệt nang xuất huyết; URL RCOG GTG34 kiểm tra HTTP 200.
- Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN occurrence 3, §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS. Bài 13601 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 đối kháng mới 2026-12-29 (Bot G 0/4, chưa push/stage/APKG)
- Nhánh thiếu: ác tính sau mãn kinh phát hiện khi mổ (mở bụng, cắt tử cung toàn phần, cắt hai phần phụ, phân giai đoạn đầy đủ tại ung thư phụ khoa; nội soi chỉ nguy cơ thấp) + tư vấn di truyền BRCA + hàng R1 §13. Nhãn §8 gộp 4 nhãn hàng thành 1 nhãn toàn bảng, tổng nhãn 40. Bảng render 6 bảng tối đa 3 cột, 0 ô rỗng. SOURCES: chỉ 07_nang_lanh_tinh.jpg chưa URL, 5 URL HTTP 200. Gate: citation exit 0, 20 occurrence, 0 BLOCK, 1 WARN occurrence 3; depth PASS; pre PASS 1 WARN caption RCOG dài. Bài 13822 từ.
- Vướng thật còn lại ghi trong images/SOURCES.md từng bài, không bịa URL ảnh fallback đã resize/crop. Không push, không stage, không APKG.

## Cập nhật vòng sửa dứt điểm P1 Bot G 0/4 ngày 30/12/2026 (chưa push/stage/APKG)
- 6 ảnh đều có URL; hiệp hội RCOG GTG34, fallback Commons 5 gồm Benign Ovarian Cyst khớp md5 thumb 1280. Nhãn ô dù §3.4, §4.2, §5.2, §5.4, §5.5, §5.6 và bảng §11.2; nang xuất huyết trên 5 dưới 10 cm siêu âm lại 2 đến 3 tháng, từ 10 cm chuyên sâu/MRI/hội chẩn; mãn kinh sớm dưới 5 năm xác nhận thoái triển, muộn từ 5 năm chuyên khoa/MRI; u lạc nội mạc dưới 10 cm và u quái trên 3 dưới 10 cm không mổ theo dõi khoảng 12 tháng; xóa bảng §11.7 mơ hồ, checklist gộp 18 bullet; caption RCOG rút ngắn giữ số in trên ảnh. WARN occurrence 3 Andreotti Radiology numeric_full_text.
- Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 13646 từ.
- Bảng render tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi; caption ảnh 0 rỗng; SOURCES.md có URL cho mọi ảnh. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật nhãn tại chỗ thay ô dù 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Bỏ toàn bộ nhãn ô dù đầu mục/toàn bảng/case/bảng tra; gắn [NGOÀI ABSTRACT] tại chỗ từng câu, bullet hoặc hàng bảng dạy chính §§0-10 chứa liều, ngưỡng hoặc mốc số chưa nằm trong abstract. Tổng 50 nhãn. Không gắn câu định tính, số đo in trên ảnh, số liệu ca/ví dụ minh họa và tóm tắt lặp §§11-12; §13 ghi rõ phạm vi này, WARN liệt kê đúng occurrence, không ghi PMID trong §13.
- Chi tiết: 1 WARN occurrence 3 Andreotti Radiology numeric_full_text; RMI/CA125 §3.4, toàn bộ mốc RCOG/ACOG §4.2, §5.2, §5.4, §5.5, caption thuật toán RCOG và 4 hàng ngưỡng §8 gắn nhãn từng câu/hàng, bỏ nhãn định tính ở case 4 và nhãn bảng tra §11.2.
- Rà P1 còn lại: bảng tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi; caption 0 rỗng, mọi ảnh trong bài có file và SOURCES.md có URL từng ảnh; ngưỡng trong bảng R0/R1 đều đã dạy ở thân bài kèm nhãn hoặc là hàng R0 không chốt số.
- Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 13539 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit P1 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit claim/nhánh/bảng/caption/ảnh: 5 bảng tối đa 3 cột, 0 ô rỗng; 6 ảnh soi mắt khớp caption, SOURCES.md 6 URL HTTP 200; số đo in trên ảnh 50,0 mm và 23,9/30,7 mm chép đúng.
- Đóng lỗ nhãn tại chỗ: 6 hàng ngưỡng bảng tra §11.2 gắn [NGOÀI ABSTRACT] từng hàng, hàng RMI I dưới 200 ghi đủ đặc điểm bất kỳ; caption thuật toán RCOG GTG34 viết lại khớp từng hộp, gồm nhánh bất kỳ có triệu chứng, không đơn giản, trên 5 cm, nhiều khoang hoặc hai bên, nhãn trong caption, rút dưới ngưỡng cảnh báo độ dài. Câu phạm vi §13 bỏ miễn nhãn tips/tổng kết. Tổng 56 nhãn.
- Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN occurrence 3 Andreotti Radiology numeric_full_text, §13 liệt kê đúng, không PMID; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 13348 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit đối kháng P1 vòng mới 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit đối kháng vòng mới: §13 R1/R0-có-claim 15/17 hàng gắn nhãn tại chỗ (2 hàng R0 không chốt số không nhãn), prose §13 mốc 10 cm và 3 cm gắn nhãn, caption RCOG bỏ nhãn ô dù đầu caption chuyển xuống cuối điểm dạy, cột 3 bảng §8/§11.2 số sau nhãn gắn nhãn riêng, câu đầu đoạn u lạc nội mạc §5.4 gắn nhãn, 3 ví dụ dạy ngưỡng và đáp án checkpoint nang 2 cm gắn nhãn, claim nêu tên RCOG/ESHRE gắn nhãn. Số còn không nhãn: đề ca, số in trên ảnh 50,0 mm và 23,9/30,7 mm chép nguyên văn, tuổi ví dụ 25/65, tên guideline và năm cập nhật, đề checkpoint (đáp án đã nhãn). Tổng 84 nhãn.
- Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 13473 từ. Bảng tối đa 3 cột, 0 ô rỗng; caption 0 rỗng, mọi ảnh có file, SOURCES.md đủ URL từng ảnh. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit P1 vòng mới 3 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit nhãn tại chỗ mọi vị trí gồm §13, caption, tips, bảng tra, bảng thuốc, tổng kết và §14: 1 WARN occurrence 3 Andreotti Radiology numeric_full_text; đóng 5 claim PMID §4, 2 câu giới thiệu RCOG GTG62/GTG34, claim ESHRE không mổ thường quy §5 và case, 4 hàng bảng công cụ §3, 3 hàng bảng tra tips và 5 tóm tắt §14 chưa nhãn; caption thuật toán đã nhãn, số in trên ảnh chép nguyên văn.
- Phân loại nhãn theo abstract trong evidence_bundle: khớp abstract ghi [ABSTRACT VERIFIED], ngoài abstract ghi [NGOÀI ABSTRACT], không gắn ô dù đầu mục. Tổng 99 nhãn ngoài abstract và 18 nhãn abstract verified. Số còn không nhãn chỉ là đề ca, ví dụ minh họa, số in trên ảnh chép nguyên văn, tên gọi/năm nguồn, mục tiêu học và câu hỏi checkpoint mà đáp án đã nhãn; hàng R0 hoãn quyết định không chốt số/liều không nhãn, hàng R0 có claim đã nhãn.
- Bảng tối đa 3 cột, 0 ô rỗng, 0 hàng lệch cột; caption 0 rỗng, mọi ảnh có file, SOURCES.md đủ URL từng ảnh; lưu đồ có nhánh cấp cứu và kế hoạch A/B.
- Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 13766 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật vòng P1 tồn Bot G 0/4 tự audit 2026-12-30 (chưa push/stage/APKG)
- Tự audit nhãn mọi claim số/liều/ngưỡng/guideline, §14, bảng và caption; bundle PMID/raw khớp bài (PMID trong bài = record trong evidence_bundle.json = file raw, SHA raw khớp bundle), nguồn không PMID liệt kê riêng trong manifest và F3_LEDGER, không ghi PMID của nguồn ngoài bundle vào bài để tránh citation không có bundle.
- Đóng P1: caption thuật toán RCOG vỡ markdown do nhãn trong alt đã chuyển nhãn ra sau link, caption 6/6 nhãn, bảng 10 hàng bổ nhãn, ESHRE hạ ABSTRACT VERIFIED xuống NGOÀI ABSTRACT khớp §14, ESGO/ESMO bổ nhãn tại claim và bổ mục §14, hàng R0 thai kỳ/thanh thiếu niên chuyển R1, §14 bổ số hiệu ACOG 174/783/218, tác giả Levine, tóm tắt RMI bỏ chữ số.
- Số còn không nhãn chỉ là đề ca/ví dụ minh họa, mục tiêu học, câu hỏi checkpoint mà đáp án đã nhãn, tên gọi/năm nguồn và hàng R0 không chốt số/không dạy claim mới; mọi hàng bảng dữ liệu ngoài R0 và mọi caption đều có nhãn tại chỗ, caption nhãn nằm sau link ảnh.
- WARN citation audit: 1 WARN occurrence 3 Andreotti Radiology numeric_full_text.
- Gate lại: citation_audit exit 0, 20 occurrence, 0 BLOCK, 1 WARN, §13 liệt kê đúng WARN và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 13947 từ, 6 ảnh, 137 nhãn ngoài abstract, 20 nhãn abstract verified. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật vòng sửa Bot G P1 2026-12-30 (chưa push/stage/APKG)
- Nang đơn giản 4 cm tiền mãn kinh không triệu chứng và nhìn đủ nang sửa thành không theo dõi thường quy theo RCOG GTG62; §5.7 bổ tế bào học phúc mạc trước thao tác, thám sát ổ bụng, cắt mạc nối dưới đại tràng, sinh thiết phúc mạc, hạch chọn lọc và ruột thừa chọn lọc; ESGO-ESMO-ESP Ledermann 2024 PMID 38307807 vào thân bài, §13, §14 và bundle; thêm ảnh siêu âm nhú phần đặc ác tính PMC; §14 bổ năm/số hiệu ACOG 174/783/218, RCOG GTG62 2011, GTG34 2016 cập nhật cuối 2025; disclosure JAMA Internal Medicine Q3 tạm IF 1,5 chưa đối chiếu JCR/SJR. Ảnh 7 gồm RCOG 1, fallback 6.
- Nhãn định tính rà tại thân bài, tips, bảng, checklist, caption, đáp án và §13; tổng 142 nhãn ngoài abstract, 20 nhãn abstract verified. Caption 0 rỗng, 7 ảnh trong bài khớp 7 file và images/SOURCES.md.
- WARN citation audit: 1 WARN occurrence 3 Andreotti Radiology numeric_full_text; §13 liệt kê đúng occurrence, không ghi số PMID trong §13.
- Gate: citation_audit exit 0, 24 occurrence, 0 BLOCK, 1 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 14444 từ, bundle 9 record. Không push, không stage, không APKG. Chờ Bot G duyệt lại, chưa tuyên bố push được.
