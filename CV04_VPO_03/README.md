# CV04_VPO_03 — Thơ Văn Lý – Trần (Tập II – Quyển Thượng)

- **Nhóm**: `CV04` | **Mã tác phẩm**: `VPO_03`
- **Phạm vi**: Sách `19..863` (`PDF 17..861`, **795 trang OCR GPU**, **772 trang đầu vào dóng hàng** sau khi loại trang khảo đính PDF 323–324, trang trắng `PDF 25` và toàn bộ 4 tác phẩm Chữ Nôm cùng phần chú thích/khảo đính Nôm đi kèm `493..535`, `688..714`, `862..873` — đủ 4 thành viên)

## 1. Quy Trình & Công Cụ
- **`01_nguon/`**: Ảnh PNG 300 DPI trích bằng `PyMuPDF` (`src/pdf_extractor.py`, lưu theo số trang PDF; ảnh bulk bỏ qua trong `.gitignore`), kèm file bổ sung trang 25 trắng `bai_03_thien_tong_chi_nam_tu_dich_nghia.txt` do chị Lưu Như cung cấp.
- **`02_ocr_tho/`**: `PaddleOCR (chinese_cht)` + `VietOCR (vgg_transformer)`, tự động dừng trước `KHẢO ĐÍNH`, `CHÚ THÍCH`, `LỜI BÀN` (`795` cặp `han/*.json`, `viet/*.json`, `ocr_results.jsonl`, `ocr_run_summary.json`).
- **`03_text_sach/`**: `han.txt`, `viet.txt` (`UTF-8 NFC`), lọc chú thích/header, chuẩn hóa ký hiệu khuyết thành `[MASK]`, xuất đồng bộ từng dòng với file `.tsv`.
- **`04_dong_hang/`**: Phân đoạn tác phẩm xuyên trang bằng `src/work_segmenter.py` (thơ 2 cột, văn xuôi/biền ngẫu, bài kèm kệ, *Niêm tụng kệ*), tách mệnh đề song hành và dóng hàng 4 cột (`Hán - Dịch âm - Dịch nghĩa - Dịch thơ`) kèm dòng tiêu đề mỗi bài; bài văn xuôi không có dịch thơ để trống cột `Dịch thơ`.

## 2. Thống kê dữ liệu bàn giao

- **5.065 dòng gồm tiêu đề**, trong đó có **284 tiêu đề** và **4.781 dòng nội dung**.
- QA tự động gắn cờ **329/4.781** dòng nội dung (**6.88%**). Các cờ độ dài và số đếm dùng để chọn mẫu rà soát.
- TSV, XLSX và hai tệp văn bản sạch khớp theo dòng.
- Đối chiếu trực tiếp các trang PDF 19, 325–345, 629 và 861 để phục hồi câu thiếu, sửa ranh giới 13 tiết *Tụng cổ* và tách ghi chú biên tập. Nội dung các tiết còn thu từ OCR cần được hậu kiểm tiếp.
- Hiệu đính 11 bài thơ theo bản in, gồm 104 dòng bốn cột, tăng ròng 54 dòng nội dung. [Số bài, trang PDF và bản hiệu đính](../config/vpo03_reviewed_works.json).
