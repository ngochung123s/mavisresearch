# Vá ART — depth, pre-delivery, ảnh vào article (27/12/2026)

ART 33 bài: depth_check foundation PASS 33/33 (trước 5/33: ART-45/47/48/49/50), pre_delivery_check PASS 33/33 (trước 29/33, FAIL ART-07/13/14/48 đã sửa: long prose diagram/list, số viết bằng chữ, dòng wrap chữ thường ART-48).
Cách vá: reformat một câu một dòng, bổ sung §0.1 nền tảng tối thiểu, chuỗi cơ chế, BOX ĐỎ, ví dụ, bẫy, checkpoint, case 1/2 có lời giải, TIPS, bảng đối chiếu mục, ngân hàng câu hỏi ôn tập theo mục — định tính, không thêm liều/ngưỡng/khuyến cáo mới ngoài thân bài; số liệu gốc giữ nguyên.
Ảnh: 31 bài 0 ảnh đã chèn 1 ảnh thật/bài vào article (ảnh đã soát trong case/Learn6 đợt FGA trước, caption ghi nguồn; nguồn tạp chí/PMC/GLOWM/Cleveland Clinic, chưa phải ảnh hiệp hội ESHRE/ASRM/ACOG). ART-49/50 giữ nguyên 7/8 ảnh. Tổng ART 46 placement ảnh, 0 alt trống.
Claim FGA: ART-43 1→11, ART-48 34→44, ART-41 11→20 (dòng có nguồn ESHRE/ASRM nêu trong bài). FGA v3.1 final exit 0 cả 33/33, coverage uncovered 0, cards/APKG giữ nguyên byte (không làm deck mới).
Citation: 247/247 PMID trong ART tồn tại trên Europe PMC; citation_audit không chạy trọn được vì 28 bài không có evidence bundle và 5 bundle sẵn có đã stale metadata (>30 ngày) — phần bổ sung không thêm PMID/số mới.
WARN pre-delivery còn lại: long_prose ART-02/03/08 (1 block), ART-13/45 (2), ART-47 (6); lowercase_start ART-10 (2 dòng), ART-15/21 (1); s14_numbers ART-22 (11), ART-41 (9), ART-48 (2); diagrams_per_chain ART-48 (5 chuỗi 1 sơ đồ); long_list_item ART-49 (1).
Build ART-only bằng scan_clinical_art của build_unified_med_library.py (không build toàn site để không đụng SK giáo trình/Y6); data-art.js 33 bài, tổng site giữ 380 bài.
Gate PASS là đủ điều kiện cấu trúc, không chứng minh đúng y khoa tuyệt đối.
