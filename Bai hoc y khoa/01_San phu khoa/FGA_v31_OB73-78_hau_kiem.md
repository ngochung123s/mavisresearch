# FGA v3.1 OB-73–78 hậu kiểm vòng 2 (30/12/2026, nhánh review, chưa merge/deploy main)

Base vòng 1: `a06a2e6105397c80d87c5ed3917a968869b495a9`. APKG ngoài scope đợt này (Hưng tạm dừng), ghi rõ không chạy.
Gate xanh cấu trúc không chứng minh đúng y khoa; coverage dưới đây là kiểm cơ học từng claim, không phải duyệt chuyên môn Bot G.

## Sửa vòng 2

- OB-74 Learn6 ca 1: 37+2 tuần DVP 1,4 cm, đáp án đánh giá/nhập viện bàn sinh trong đợt này, không chờ lịch thường.
- OB-74 Learn6 ca 2: khôi phục Doppler rốn mất sóng tâm trương + huyết áp tăng + protein niệu, đáp án nhập viện đánh giá mẹ và thai song song.
- OB-76 Learn6 ca 2: bỏ "làm trống sữa" khỏi đáp án đúng; đỏ lan + sốt + thất bại chăm sóc ban đầu, kháng sinh theo ABM Protocol #36, tiếp tục bú theo nhu cầu khi phù hợp, không hút kiệt.
- OB-77 Markdown dòng 348/446 và mọi chỗ lặp (458, 525, bảng tra nhanh, mục 12 điểm 6, tóm tắt nguồn mục 14 số 8): đang cho bú ≥30 tuổi khối sờ thấy/đau khu trú theo ACR Lactation variant 5, nhũ ảnh/DBT chẩn đoán đầu tay, siêu âm đích bổ sung/phối hợp, không tương đương khi đứng riêng. Không mở rộng sang tiết dịch núm (variant 6/7) hay thai kỳ (Pregnancy variant 5 giữ nguyên).
- Nguồn bổ sung: SMFM Consult #46 link AJOG toàn văn vào OB-75 mục 14 + evidence bundle/manifest; ABM #36 link Sage và LactMed NBK501289 vào OB-76 mục 14 + bundle/manifest; ACR Lactation topicId=363 vào OB-77 bundle/manifest (narrative variant 5 đối chiếu toàn văn 30/12/2026). Phạm vi đọc ghi trong `supplementary_sources`: AJOG lượt này chỉ thấy abstract + tài liệu tham khảo (toàn văn sau đăng nhập, reviewer vòng 2 đã đối chiếu); LactMed lượt này gặp reCAPTCHA (reviewer vòng 2 đã đối chiếu tại URL đó).
- Learn6 dựng lại 6 trang từ Markdown hiện hành: tầng 1–6 render ảnh/bảng thật, `<pre>` chỉ cho sơ đồ fence; tổng 29 thẻ img (tầng 3: 6, tầng 5: 23/23 ảnh bài), tầng 5 có ảnh cả 6 trang; SHA256 byte thật Markdown cập nhật ở đầu trang và mục hash; giữ 18 ca, phân bố đáp án A3 B7 C7 D1, khóa chấm khớp chữ đáp án giải thích 18/18.
- Builder chính thức đã chạy: data.js v20261230_160152, tổng 460 bài, Sản LS 90 record trong data-san.js, 6 record OB-73–78 chứa bản mới, câu cũ đã sửa vắng mặt; cache key app.html/mobile.html/checklist.html đồng bộ v20261230_160152; builder xóa 15 media OB-09/10/11 đã khôi phục nguyên trạng, media OB-73–78 đủ 23/23.

## Coverage claim/exclusion từng bài (cơ học, scope ghi rõ)

Ứng viên claim: dòng ngoài mục 14 chứa số kèm đơn vị/ngưỡng hoặc tên guideline/hiệp hội.
Link trực tiếp: cùng dòng có PMID, tên guideline/hiệp hội, excerpt nguồn hoặc trỏ mục 14.
Exclusion có lý do: định nghĩa/cơ chế suy luận sư phạm, bảng tra lặp thân bài, bảng thuốc/tips/tóm tắt lặp, ca giả định/checkpoint, caption ảnh, áp dụng Việt Nam/SOP cơ sở.
Uncovered: ứng viên còn lại, liệt kê dòng để soát tiếp; không ép về 0 bằng exclusion.

| Bài | Ứng viên | Link trực tiếp | Exclusion | Uncovered | Coverage |
|---|---:|---:|---|---:|---:|
| OB-73 | 107 | 72 | 28 (định nghĩa/cơ chế 10; bảng tra 3; tips/tóm tắt 5; VN/SOP 1; ca/checkpoint 9) | 7 | 100/107 = 93,5% |
| OB-74 | 84 | 14 | 47 (định nghĩa/cơ chế 9; caption 1; bảng tra 10; ca/checkpoint 18; tips/tóm tắt 9) | 23 | 61/84 = 72,6% |
| OB-75 | 92 | 24 | 45 (bảng tra 12; định nghĩa/cơ chế 10; caption 2; VN/SOP 1; ca/checkpoint 14; tips/tóm tắt 6) | 23 | 69/92 = 75,0% |
| OB-76 | 59 | 21 | 18 (định nghĩa/cơ chế 1; ca/checkpoint 12; bảng tra 5) | 20 | 39/59 = 66,1% |
| OB-77 | 65 | 50 | 10 (định nghĩa/cơ chế 1; bảng tra 3; ca/checkpoint 6) | 5 | 60/65 = 92,3% |
| OB-78 | 158 | 85 | 35 (bảng tra 15; định nghĩa/cơ chế 1; caption 2; tips/tóm tắt 7; VN/SOP 3; ca/checkpoint 7) | 38 | 120/158 = 75,9% |

Dòng uncovered: OB-73: 427, 475, 485, 487, 495, 714, 757. OB-74: 25, 37, 46, 81, 257, 274, 341, 400, 402, 424, 442, 508, 510, 592, 608, 678, 685, 687, 696, 697, 698, 716, 718. OB-75: 33, 52, 54, 56, 284, 296, 306, 395, 397, 399, 401, 403, 407, 431, 445, 469, 567, 581, 585, 608, 621, 653, 683. OB-76: 443, 445, 477, 491, 503, 517, 519, 523, 532, 542, 549, 587, 592, 633, 646, 650, 652, 654, 798, 799. OB-77: 282, 304, 483, 661, 1076. OB-78: 22, 235, 260, 261, 292, 294, 296, 327, 329, 337, 346, 350, 362, 368, 376, 399, 426, 428, 430, 432, 434, 444, 446, 453, 455, 457, 470, 474, 482, 595, 602, 616, 653, 658, 669, 677, 719, 723.
Phần lớn uncovered là ngưỡng/liều dạy ở thân bài mà nguồn nằm ở mục bằng chứng/mục 14 không cùng dòng; đây là tồn tại để Bot G soát ngữ nghĩa, không tự kết luận sai.

## Gate từng bài (bản cuối vòng 2)

| Bài | depth disease | depth foundation | citation_audit | pre-delivery |
|---|---|---|---|---|
| OB-73 | PASS | PASS | 4 total, 0 WARN, 0 BLOCK | PASS, 0 FAIL, 2 WARN |
| OB-74 | PASS | FAIL mục 0.1 12/15 dòng | 7 total, 1 WARN, 1 BLOCK | PASS, 0 FAIL, 2 WARN |
| OB-75 | PASS | FAIL mục 0.1 8/15 dòng | 9 total, 1 WARN, 0 BLOCK | PASS, 0 FAIL, 1 WARN |
| OB-76 | PASS | FAIL mục 0.1 10/15 dòng | 10 total, 5 WARN, 0 BLOCK | PASS, 0 FAIL, 1 WARN |
| OB-77 | PASS | FAIL mục 0.1 10/15 dòng | 10 total, 6 WARN, 0 BLOCK | PASS, 0 FAIL, 0 WARN |
| OB-78 | PASS | PASS | 16 total, 2 WARN, 6 BLOCK | PASS, 0 FAIL, 1 WARN |

WARN citation (không ép 0): OB-74 #1 PMID 34011889 Q1/Q2 + claim cụ thể cần đối chiếu toàn văn. OB-75 #1 PMID 30048635 cùng lý do, claim cụ thể do dãy số trong URL AJOG ở mục 14. OB-76 #2 PMID 33481531, #4 PMID 35921640, #5 PMID 35927462 Q1/Q2 + claim cụ thể; #3 và #8 PMID 35576513 tạp chí Breastfeeding Medicine chưa có trong journal map (unknown journal), nội dung là ABM Protocol #36 đúng chủ đề. OB-77 #1 PMID 38687503, #2/#7 PMID 39388713, #4/#8 PMID 37236740 Q1/Q2 + claim cụ thể; #10 PMID 20603440 Annals of Oncology chưa có trong journal map. OB-78 #7 PMID 40924411 Q1/Q2 + claim cụ thể; #11 PMID 30070803 WHO unknown journal. OB-73: 0 WARN.
BLOCK citation còn chặn live theo rule 37: OB-74 #5 PMID 33093409 claim_abstract; OB-78 #1 PMID 21099592, #2–4 PMID 38096556, #5 PMID 33686760, #6 PMID 30070803 numeric_full_text (số trong cửa sổ claim, gồm excerpt [NGOÀI ABSTRACT] và chính số PMID, không nằm trong abstract của bundle). Hai nhóm BLOCK này có từ trước vòng 2, không do sửa vòng 2 gây ra; chưa xử lý bằng cách nới gate hay thêm quote giả.
WARN pre-delivery: đoạn dài và số sơ đồ mỗi chuỗi cơ chế, chi tiết trong log chạy gate; 0 FAIL cả 6 bài.

Kết luận: đủ điều kiện soát lại trên nhánh review; chưa đủ điều kiện merge/deploy main vì citation BLOCK OB-74/OB-78, depth foundation mục 0.1 OB-74–77, coverage uncovered chưa soát ngữ nghĩa, và APKG ngoài scope.
