# FGA v3.1 OB-73–78 hậu kiểm vòng citation (30/12/2026, nhánh review, chưa merge/deploy main)

Base vòng 2: `1a672139fa0af1879980d4a9a7362750cb3e620c`. APKG ngoài scope đợt này (Hưng tạm dừng), ghi rõ không chạy.
Gate xanh cấu trúc không chứng minh đúng y khoa; coverage dưới đây là kiểm cơ học từng claim, không phải duyệt chuyên môn Bot G.

## Sửa vòng citation

- OB-74 mục 14 số 5 và OB-75 mục 14 số 5: định danh cũ trỏ tới thư bình luận của Siegler và cộng sự về Practice Bulletin, không phải guideline, và abstract trong bundle OB-74 là hướng dẫn gửi thư của tạp chí. Đã sửa đúng Practice Bulletin vỡ ối trước chuyển dạ của ACOG, abstract gốc Europe PMC, DOI đúng của guideline, raw Europe PMC/OpenAlex/Crossref cho OB-74 và raw Europe PMC cho OB-75, manifest/bundle đồng bộ, hash tính bằng helper của evidence_bundle. Claim trong bài chỉ ở mức định tính theo abstract; mốc và tần suất cụ thể ngoài abstract vẫn gắn nhãn [NGOÀI ABSTRACT] tại chỗ.
- OB-78 mục 4.1: excerpt Zhang đối chiếu abstract gốc và toàn văn PMC; số là ngưỡng chậm vẫn sinh thường, không phải lệnh chờ.
- OB-78 mục 4.2: bốn excerpt ACOG Clinical Practice Guideline số 8 đối chiếu toàn văn LWW, gắn [FULL TEXT VERIFIED] kèm URL ACOG tại chỗ, claim_quote và phạm vi toàn văn lưu trong bundle; abstract không ghi các số này.
- OB-78 mục 4.3: mốc giai đoạn hoạt động WHO đối chiếu excerpt toàn văn WHO 2018, giữ [NGOÀI ABSTRACT] vì abstract không ghi mốc; ngưỡng Labour Care Guide đối chiếu manual WHO 2020 dạng PDF [FULL TEXT VERIFIED] và số in trên biểu mẫu trong ảnh mục 3.4, không gán số biểu mẫu cho bài giới thiệu của Hofmeyr và cộng sự, manual ghi ở mục 14 số 11 và record official trong bundle.
- Không nới gate, không quote giả, không xóa số lâm sàng đã truy được để lách parser. WARN numeric_full_text còn lại ở OB-78 là do cửa sổ claim chứa số định danh, năm, số guideline và số trong URL không nằm trong abstract/excerpt; số lâm sàng trong excerpt đã đối chiếu như trên.
- Mục 0.1 OB-74 và OB-75 đủ 16 dòng foundation, OB-76 và OB-77 đủ 24 dòng, OB-73 giữ 25 dòng, OB-78 giữ 22 dòng; depth foundation và disease PASS cả 6 bài.
- Learn6 dựng lại 6 trang từ Markdown hiện hành: SHA256 byte thật Markdown cập nhật ở đầu trang và mục hash, tổng 29 thẻ img (tầng 3: 6, tầng 5: 23/23 ảnh bài), 18 ca giữ nguyên, phân bố đáp án A3 B7 C7 D1, khóa chấm khớp chữ đáp án giải thích 18/18.
- Builder chính thức đã chạy với nguồn Sản đúng: data.js v20261230_161136, tổng 460 bài, Sản LS 90 record trong data-san.js, 6 record OB-73–78 chứa bản mới, định danh cũ đã sửa vắng mặt trong data-san.js; cache key app.html/mobile.html/checklist.html đồng bộ v20261230_161136; builder xóa 15 media OB-09/10/11 đã khôi phục nguyên trạng, media OB-73–78 đủ 23/23.

## Coverage claim/exclusion từng bài (cơ học, scope ghi rõ)

Ứng viên claim: dòng ngoài mục 14 chứa số kèm đơn vị/ngưỡng hoặc tên guideline/hiệp hội.
Link trực tiếp: cùng dòng có PMID, tên guideline/hiệp hội, excerpt nguồn hoặc trỏ mục 14.
Exclusion có lý do: định nghĩa/cơ chế suy luận sư phạm, bảng tra lặp thân bài, bảng thuốc/tips/tóm tắt lặp, ca giả định/checkpoint, caption ảnh, áp dụng Việt Nam/SOP cơ sở.
Uncovered: ứng viên còn lại, liệt kê dòng để soát tiếp; không ép về 0 bằng exclusion.

| Bài | Ứng viên | Link trực tiếp | Exclusion | Uncovered | Coverage |
|---|---:|---:|---|---:|---:|
| OB-73 | 107 | 72 | 28 (định nghĩa/cơ chế 10; bảng tra 3; tips/tóm tắt 5; VN/SOP 1; ca/checkpoint 9) | 7 | 100/107 = 93,5% |
| OB-74 | 84 | 14 | 47 (định nghĩa/cơ chế 9; caption 1; bảng tra 10; ca/checkpoint 18; tips/tóm tắt 9) | 23 | 61/84 = 72,6% |
| OB-75 | 93 | 25 | 45 (bảng tra 12; định nghĩa/cơ chế 10; caption 2; VN/SOP 1; ca/checkpoint 14; tips/tóm tắt 6) | 23 | 70/93 = 75,3% |
| OB-76 | 59 | 21 | 18 (định nghĩa/cơ chế 1; ca/checkpoint 12; bảng tra 5) | 20 | 39/59 = 66,1% |
| OB-77 | 64 | 49 | 10 (định nghĩa/cơ chế 1; bảng tra 3; ca/checkpoint 6) | 5 | 59/64 = 92,2% |
| OB-78 | 157 | 85 | 35 (bảng tra 15; định nghĩa/cơ chế 1; caption 2; tips/tóm tắt 7; VN/SOP 3; ca/checkpoint 7) | 37 | 120/157 = 76,4% |

Dòng uncovered: OB-73: 427, 475, 485, 487, 495, 714, 757. OB-74: 25, 37, 46, 93, 269, 286, 353, 412, 414, 436, 454, 520, 522, 604, 620, 690, 697, 699, 708, 709, 710, 728, 730. OB-75: 33, 52, 54, 56, 308, 320, 330, 419, 421, 423, 425, 427, 431, 455, 469, 493, 591, 605, 609, 632, 645, 677, 707. OB-76: 476, 478, 510, 524, 536, 550, 552, 556, 565, 575, 582, 620, 625, 666, 679, 683, 685, 687, 831, 832. OB-77: 315, 337, 516, 694, 1109. OB-78: 22, 235, 260, 261, 292, 294, 296, 327, 329, 337, 346, 350, 362, 368, 376, 399, 426, 428, 430, 432, 434, 444, 446, 453, 455, 457, 470, 474, 599, 606, 620, 657, 662, 673, 681, 723, 727.
Phần lớn uncovered là ngưỡng/liều dạy ở thân bài mà nguồn nằm ở mục bằng chứng/mục 14 không cùng dòng; đây là tồn tại để Bot G soát ngữ nghĩa, không tự kết luận sai.

## Gate từng bài (bản cuối vòng citation)

| Bài | depth disease | depth foundation | citation_audit | pre-delivery |
|---|---|---|---|---|
| OB-73 | PASS | PASS, mục 0.1 25 dòng | 4 total, 0 WARN, 0 BLOCK | PASS, 0 FAIL, 2 WARN |
| OB-74 | PASS | PASS, mục 0.1 16 dòng | 7 total, 1 WARN, 0 BLOCK | PASS, 0 FAIL, 2 WARN |
| OB-75 | PASS | PASS, mục 0.1 16 dòng | 9 total, 1 WARN, 0 BLOCK | PASS, 0 FAIL, 1 WARN |
| OB-76 | PASS | PASS, mục 0.1 24 dòng | 10 total, 5 WARN, 0 BLOCK | PASS, 0 FAIL, 1 WARN |
| OB-77 | PASS | PASS, mục 0.1 24 dòng | 10 total, 5 WARN, 0 BLOCK | PASS, 0 FAIL, 0 WARN |
| OB-78 | PASS | PASS, mục 0.1 22 dòng | 16 total, 6 WARN, 0 BLOCK | PASS, 0 FAIL, 2 WARN |

WARN citation (không ép 0): OB-73: 0 WARN. OB-74 lượt 1 ACOG giám sát thai trước sinh, Q1 kèm nhận định cụ thể cần đối chiếu toàn văn. OB-75 lượt 1 SMFM Consult Series đa ối, Q1 kèm nhận định cụ thể cần đối chiếu toàn văn. OB-76 lượt 2 ACOG Breastfeeding Challenges, lượt 4 AAP Breastfeeding and the Use of Human Milk, lượt 5 AAP hyperbilirubinemia, đều Q1 kèm nhận định cụ thể; lượt 3 và 8 ABM Protocol số 36, tạp chí Breastfeeding Medicine chưa có trong journal map, nội dung đúng chủ đề viêm vú. OB-77 lượt 1 USPSTF JAMA, lượt 2 và 7 ACOG Clinical Practice Update, lượt 4 và 8 ACR khối vú sờ thấy, đều Q1/Q2 kèm nhận định cụ thể cần đối chiếu toàn văn/bảng biến thể. OB-78 lượt 1 Zhang, lượt 2 và 3 ACOG Clinical Practice Guideline số 8, lượt 6 WHO 2018, đều WARN numeric_full_text do số định danh/năm/URL trong cửa sổ claim dù excerpt đã đối chiếu abstract/toàn văn như trên; lượt 7 ACOG Clinical Practice Guideline số 9 Q1 kèm nhận định cụ thể; lượt 11 WHO 2018 unknown journal vì là guideline tổ chức quốc tế, không phải tạp chí trong bảng quartile.
BLOCK citation: 0 cả 6 bài. Hai nhóm BLOCK cũ OB-74 claim_abstract và OB-78 numeric_full_text đã xử lý bằng sửa định danh/abstract/excerpt/bundle đúng scope như trên, không nới gate hay quote giả; WARN còn lại liệt kê đầy đủ ở đây và mục 13 từng bài.
WARN pre-delivery: đoạn dài và số sơ đồ mỗi chuỗi cơ chế, chi tiết trong log chạy gate; 0 FAIL cả 6 bài.

Kết luận: đủ điều kiện soát lại trên nhánh review; chưa merge/deploy main trong lượt này. Tồn tại trước live: coverage uncovered chưa soát ngữ nghĩa Bot G, WARN citation/pre-delivery như trên, và APKG ngoài scope.
