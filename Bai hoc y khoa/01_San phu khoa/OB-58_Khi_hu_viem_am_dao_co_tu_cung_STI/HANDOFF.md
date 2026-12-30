# HANDOFF OB-58 — Đợt 2 SAN, sửa P1 vòng Bot G, chưa push, không stage/APKG
Bài: OB-58_Khi_hu_viem_am_dao_co_tu_cung_STI.md (10605 từ, §§0-14)
Sửa P1 Bot G thay ảnh pH: xóa ảnh thang 7-14 không thấy vùng 4,5, thay bảng màu giấy pH âm đạo thang hẹp 4,5-7,5 UCSF/Zuckerberg San Francisco General Hospital đặt đúng §3.3 pH/Amsel, caption chép mốc 4.5-7.5 và màu, ghi thang bắt đầu 4,5, pH bình thường 3,8-4,5 và ngưỡng Amsel trên 4,5 theo CDC; đã tìm CDC PHIL/ASCCP nhưng không thấy ảnh que pH phù hợp, ảnh là fallback đại học/bệnh viện và §13 ghi rõ giới hạn này.
Ảnh: 8 ảnh: CDC PHIL 2, UCSF/Zuckerberg San Francisco General Hospital 1, Wikimedia Commons 5; caption nguồn đầy đủ, 0 caption rỗng. Nguồn ở images/SOURCES.md.
Bundle: evidence_bundle.json + raw/pubmed_*.xml, ledger F3_LEDGER.md, plan F3_PLAN.md.
Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN: #6 PMID 40043236 numeric_full_text; #7 PMID 30297322 numeric_full_text; #8 PMID 35416973 numeric_full_text; #9 PMID 30247363 numeric_full_text (liệt kê §13). Depth disease PASS. Pre-delivery PASS 0 FAIL 0 WARN.
Giới hạn: chi tiết ngoài abstract gắn [NGOÀI ABSTRACT] tại chỗ và §13; Bot G chưa push; không stage/push/APKG.

## Cập nhật vòng P1 Bot G 2026-12-29 (sửa sâu, chưa push/stage/APKG)
- 51 nhãn (gỡ lặp, giữ liều §8/§13), BV tái phát/Candida nặng-tái phát-thai/trichomonas/chlamydia-lậu bạn tình-test of cure chốt, caption pH màu và Gram lậu sửa, case diễn tiến.
- Ảnh: SOURCES.md mở rộng từng file (nguồn/loại nguồn/nội dung soi mắt khớp caption), hiệp hội ưu tiên, fallback ghi rõ.
- Gate: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN (#6 StepUp, #7/#8 trichomonas, #9 ACOG khám chậu, đều numeric_full_text), §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS 0 FAIL 1 WARN caption pH dài.
- Bài 11796 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 đối kháng 2026-12-29 (Bot G 0/4, sửa tiếp, chưa push/stage/APKG)
- nhánh doxy-PEP CDC chỉ nhóm khuyến cáo kèm liều và mốc giờ, xâm hại tình dục gồm dự phòng HIV, tránh thai khẩn cấp, kháng sinh kinh nghiệm theo cân nặng và vị thành niên; ảnh Candida thay bằng CDC PHIL 15641 soi mắt; SOURCES bổ sung URL.
- Nhãn ngoài abstract bỏ lặp trong bảng R0 và R1 ở §13, giữ gắn tại chỗ trong thân bài; §13 liệt kê đúng WARN occurrence, không ghi PMID.
- Gate lại bằng bản custom-skills: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN occurrence 6, 7, 8, 9; depth disease PASS; pre-delivery PASS. Bài 12407 từ.
- Vướng thật còn lại: một số ảnh fallback đã resize hoặc crop nên URL gốc chưa truy được, đã ghi rõ trong images/SOURCES.md, không bịa URL; hiệp hội không có ảnh tương đương dùng được cho các điểm dạy đó.


## Cập nhật vòng P1 Bot G 0/4 sửa bảng §13 và padding 2026-12-29 (chưa push/stage/APKG)
- Bảng §13: hàng R1 doxy-PEP và xâm hại bị tách đã gộp vào bảng R0/R1, ô nguồn Amsel điền CDC 2021, dọn dấu phẩy treo; render §13 đúng 1 bảng 16 hàng, mọi bảng tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi.
- Padding: §11.5 bỏ 30 bullet filler thay mẫu ghi hồ sơ riêng khí hư và bạn tình 11 mục; §11.6 thay 9 câu rà soát riêng NAAT, thai kỳ, bạn tình; §11.7 xóa bullet lặp bảng, thay hướng dẫn đồng nhiễm, viêm vùng chậu và thai kỳ thắng hàng đơn lẻ.
- Liều và nhãn: §8 bổ nhãn ngoài abstract cho hàng viêm cổ tử cung và bạn tình chlamydia, lậu, nhãn abstract verified cho StepUp. Ảnh: SOURCES sửa đếm CDC PHIL 3 cộng UCSF 1 cộng Commons 4 bằng 8, hàng Candida sửa đúng CDC PHIL 15641 nhuộm Gram soi mắt, hàng pH điền nguồn UCSF; URL CDC PHIL kiểm tra HTTP 200.
- Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN occurrence 6, 7, 8, 9, §13 liệt kê đúng occurrence không ghi PMID; depth disease PASS; pre-delivery PASS. Bài 11928 từ. Không push, không stage, không APKG.

## Cập nhật vòng P1 đối kháng mới 2026-12-29 (Bot G 0/4, chưa push/stage/APKG)
- Nhánh thiếu: bạn tình nữ trichomonas/BV, dị ứng metronidazole, rà warfarin + hàng R0 §13; bổ nhãn liều bạn tình chlamydia/lậu và mốc kiêng quan hệ §5; §13 sửa đếm ảnh CDC PHIL 2 thành 3. Nhãn §8 gộp 15 nhãn hàng CDC thành 1 nhãn toàn bảng (StepUp giữ abstract verified), tổng nhãn 41. Bảng render 5 bảng tối đa 3 cột, 0 ô rỗng. SOURCES: danh sách đúng 5 file chưa URL, 3 URL HTTP 200. Gate: citation exit 0, 19 occurrence, 0 BLOCK, 4 WARN occurrence 6, 7, 8, 9; depth PASS; pre PASS 1 WARN caption pH dài. Bài 12115 từ.
- Vướng thật còn lại ghi trong images/SOURCES.md từng bài, không bịa URL ảnh fallback đã resize/crop. Không push, không stage, không APKG.

## Cập nhật vòng sửa dứt điểm P1 Bot G 0/4 ngày 30/12/2026 (chưa push/stage/APKG)
- 8 ảnh đều có URL; CDC PHIL viêm cổ tử cung 6495, Candida 15641, cổ tử cung dâu tây 5240 thay ảnh dịch bọt không truy URL, pH UCSF/ZSFG fallback đại học bệnh viện, Commons còn lại. Nhãn ô dù §4.4, §5.1 đến §5.7 và case Candida; Candida nặng fluconazole 2 liều cách 72 giờ tách khỏi tái phát tấn công tổng 3 liều rồi duy trì mỗi tuần 6 tháng, đồng bộ §5.3, §8, §13; xóa bảng §11.7, checklist theo trạm; caption pH rút ngắn giữ thang 4.5 đến 7.5. WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infectious Diseases, 8 Kissinger Clinical Infectious Diseases, 9 ACOG Obstetrics and Gynecology, đều numeric_full_text.
- Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 11979 từ.
- Bảng render tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi; caption ảnh 0 rỗng; SOURCES.md có URL cho mọi ảnh. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật nhãn tại chỗ thay ô dù 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Bỏ toàn bộ nhãn ô dù đầu mục/toàn bảng/case/bảng tra; gắn [NGOÀI ABSTRACT] tại chỗ từng câu, bullet hoặc hàng bảng dạy chính §§0-10 chứa liều, ngưỡng hoặc mốc số chưa nằm trong abstract. Tổng 55 nhãn. Không gắn câu định tính, số đo in trên ảnh, số liệu ca/ví dụ minh họa và tóm tắt lặp §§11-12; §13 ghi rõ phạm vi này, WARN liệt kê đúng occurrence, không ghi PMID trong §13.
- Chi tiết: 4 WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infectious Diseases, 8 Kissinger Clinical Infectious Diseases, 9 ACOG Obstetrics and Gynecology, đều numeric_full_text; mọi liều/mốc CDC §4.4, §5.1 đến §5.7, phác đồ mẫu, 14 hàng liều §8 (hàng StepUp giữ abstract verified, hàng viêm cổ tử cung không số liều) và mốc case 2/3 gắn nhãn từng câu/hàng.
- Rà P1 còn lại: bảng tối đa 3 cột, 0 ô rỗng, 0 hàng mồ côi; caption 0 rỗng, mọi ảnh trong bài có file và SOURCES.md có URL từng ảnh; ngưỡng trong bảng R0/R1 đều đã dạy ở thân bài kèm nhãn hoặc là hàng R0 không chốt số.
- Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 11868 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit P1 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit claim/nhánh/bảng/caption/ảnh: 4 bảng tối đa 3 cột, 0 ô rỗng; 8 ảnh soi mắt khớp caption, SOURCES.md 8 URL HTTP 200; bảng màu pH 4,5 đến 7,5 chép đúng mốc và màu; nén ảnh clue cell từ 1846 KB xuống 328 KB giữ nguyên kích thước.
- Đóng lỗ nhãn tại chỗ: tip trichomonas 7 ngày, đáp án checkpoint §12 metronidazole/ceftriaxone/doxycycline từng liều và ngưỡng pH trong caption đều gắn [NGOÀI ABSTRACT] tại chỗ, bỏ nhãn trùng sau ảnh; câu phạm vi §13 bỏ miễn nhãn tips/tổng kết. Tổng 59 nhãn.
- Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infectious Diseases, 8 Kissinger Clinical Infectious Diseases, 9 ACOG Obstetrics and Gynecology, đều numeric_full_text, §13 liệt kê đúng, không PMID; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 11644 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit đối kháng P1 vòng mới 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit đối kháng vòng mới: §13 14/16 hàng gắn nhãn tại chỗ (hàng StepUp giữ ABSTRACT VERIFIED, 2 hàng R0 không chốt liều không nhãn), prose §13 ngưỡng pH gắn nhãn, cột 3 bảng §8 sáu mốc sau nhãn (latex 5 ngày, azole thai kỳ 7 ngày, xét nghiệm khỏi bệnh, xét nghiệm lại doxy-PEP, HIV/tránh thai khẩn cấp, bạn tình 60 ngày) gắn nhãn riêng, claim nêu tên CDC ở BOX ĐỎ, lưu đồ, caption Gram, thân bài, case và mâu thuẫn gắn nhãn. Số còn không nhãn chỉ là đề ca và ví dụ đặt thuốc nấm 3 ngày. Tổng 90 nhãn.
- Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 11775 từ. Bảng tối đa 3 cột, 0 ô rỗng; caption 0 rỗng, mọi ảnh có file, SOURCES.md đủ URL từng ảnh. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật tự audit P1 vòng mới 3 2026-12-30 (Bot G 0/4, chưa push/stage/APKG)
- Tự audit nhãn tại chỗ mọi vị trí gồm §13, caption, tips, bảng tra, bảng thuốc, tổng kết và §14: 4 WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infectious Diseases, 8 Kissinger Clinical Infectious Diseases, 9 ACOG Obstetrics and Gynecology, đều numeric_full_text; đóng 7 claim PMID §0/§3/§4, CDC disulfiram, hàng viêm cổ tử cung bảng §8, tips mâu thuẫn CDC/StepUp và bullet phác đồ, 4 hàng bảng tra tips, 5 caption quản lý/Amsel, hàng StepUp §13 gắn nhãn tại ô claim và 5 tóm tắt §14 chưa nhãn.
- Phân loại nhãn theo abstract trong evidence_bundle: khớp abstract ghi [ABSTRACT VERIFIED], ngoài abstract ghi [NGOÀI ABSTRACT], không gắn ô dù đầu mục. Tổng 118 nhãn ngoài abstract và 16 nhãn abstract verified. Số còn không nhãn chỉ là đề ca, ví dụ minh họa, số in trên ảnh chép nguyên văn, tên gọi/năm nguồn, mục tiêu học và câu hỏi checkpoint mà đáp án đã nhãn; hàng R0 hoãn quyết định không chốt số/liều không nhãn, hàng R0 có claim đã nhãn.
- Bảng tối đa 3 cột, 0 ô rỗng, 0 hàng lệch cột; caption 0 rỗng, mọi ảnh có file, SOURCES.md đủ URL từng ảnh; lưu đồ có nhánh cấp cứu và kế hoạch A/B.
- Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN, §13 liệt kê đúng WARN occurrence và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 12093 từ. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật vòng P1 tồn Bot G 0/4 tự audit 2026-12-30 (chưa push/stage/APKG)
- Tự audit nhãn mọi claim số/liều/ngưỡng/guideline, §14, bảng và caption; bundle PMID/raw khớp bài (PMID trong bài = record trong evidence_bundle.json = file raw, SHA raw khớp bundle), nguồn không PMID liệt kê riêng trong manifest và F3_LEDGER, không ghi PMID của nguồn ngoài bundle vào bài để tránh citation không có bundle.
- Đóng P1: caption 7/8 vỡ markdown do nhãn trong alt đã chuyển nhãn ra sau link, caption 8/8 nhãn, bảng 8 hàng bổ nhãn, hàng §13 Candida nặng ô nguồn rỗng/trùng đã sửa thành đúng 3 cột CDC 2021, hàng R0 bạn tình nữ chuyển R1, §14 bổ số hiệu ACOG 215/168/754/128 và DOI/tác giả guideline doxy-PEP, bỏ dòng trống trước mục 9.
- Số còn không nhãn chỉ là đề ca/ví dụ minh họa, mục tiêu học, câu hỏi checkpoint mà đáp án đã nhãn, tên gọi/năm nguồn và hàng R0 không chốt số/không dạy claim mới; mọi hàng bảng dữ liệu ngoài R0 và mọi caption đều có nhãn tại chỗ, caption nhãn nằm sau link ảnh.
- WARN citation audit: 4 WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infect Dis, 8 Kissinger Clin Infect Dis, 9 ACOG Committee Opinion khám chậu, đều numeric_full_text.
- Gate lại: citation_audit exit 0, 19 occurrence, 0 BLOCK, 4 WARN, §13 liệt kê đúng WARN và không ghi số PMID trong §13; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 12165 từ, 8 ảnh, 128 nhãn ngoài abstract, 16 nhãn abstract verified. Không push, không stage, không APKG. Chưa tuyên bố Bot G đã duyệt lại.

## Cập nhật vòng sửa Bot G P1 2026-12-30 (chưa push/stage/APKG)
- Bổ tầm soát chlamydia/lậu hằng năm người nữ hoạt động tình dục dưới 25 tuổi và nguy cơ tăng từ 25 tuổi; doxy-PEP PMID 38833414 vào thân bài, §14, raw và bundle; caption 05 sửa dịch trắng vàng góc dưới phải, lỗ ngoài không rõ, ảnh tĩnh không chứng minh dễ chảy máu; thêm heading bạn tình nữ; Mycoplasma genitalium bổ kháng macrolide và phác đồ hai giai đoạn; disclosure Clinical Infectious Diseases Q3 tạm IF 1,5 chưa đối chiếu JCR/SJR, không xóa WARN; §14 bổ năm/số hiệu. Ảnh giữ 8 gồm CDC/UCSF bệnh viện và fallback theo SOURCES.
- Nhãn định tính rà tại thân bài, tips, bảng, checklist, caption, đáp án và §13; tổng 135 nhãn ngoài abstract, 20 nhãn abstract verified. Caption 0 rỗng, 8 ảnh trong bài khớp 8 file và images/SOURCES.md.
- WARN citation audit: 5 WARN occurrence 6 Vodstrcil NEJM, 7 Kissinger Lancet Infectious Diseases, 8 Kissinger Clinical Infectious Diseases, 9 ACOG Obstetrics and Gynecology, 12 Bachmann MMWR, đều numeric_full_text; §13 liệt kê đúng occurrence, không ghi số PMID trong §13.
- Gate: citation_audit exit 0, 22 occurrence, 0 BLOCK, 5 WARN; depth disease PASS; pre-delivery PASS 0 FAIL 0 WARN. Bài 12797 từ, bundle 9 record. Không push, không stage, không APKG. Chờ Bot G duyệt lại, chưa tuyên bố push được.
