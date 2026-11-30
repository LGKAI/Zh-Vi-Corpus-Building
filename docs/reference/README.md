# Dữ liệu tham khảo VPR_14 của CV03

Mẫu hai cột lấy từ *Văn sách thi Đình Thăng Long - Hà Nội*, Tập 3, Bài 1 của Trạng nguyên Lương Thế Vinh. Phạm vi gồm hai trang đầu phần Hán (trang sách 102–103) và hai ảnh trang dịch tương ứng (trang sách 91–92).

| Thư mục | Nội dung |
| --- | --- |
| `01_nguon/han` và `01_nguon/viet` | Hai ảnh nguồn mỗi ngôn ngữ. |
| `02_ocr_tho/han` và `02_ocr_tho/viet` | Hai tệp văn bản thô mỗi ngôn ngữ. Chữ Hán dùng Tesseract `chi_tra_vert` theo ghi chép của mẫu. Phần Việt lấy từ lớp văn bản số. |
| `03_text_sach` | `han.txt` và `viet.txt`, mỗi tệp 15 dòng. |
| `04_dong_hang` | 15 cặp Hán–Việt từ phần mở đầu đề Chế sách đến câu cuối trang Hán thứ hai. |

[TSV](04_dong_hang/VPR_14_parallel.tsv) có hai trường trên mỗi dòng, phân cách bằng tab. [Excel](04_dong_hang/VPR_14_parallel.xlsx) có sheet `Sheet1` với hai cột `han` và `vi`. Đã kiểm tra 15 hàng dữ liệu khớp TSV và hai tệp văn bản sạch. Mẫu này dùng để tham khảo cách tổ chức nguồn và dóng hàng. Ba bộ CV04 dùng cơ cấu bốn cột trong [README gốc](../../README.md).
