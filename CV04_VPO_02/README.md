# VPO_02 Thể loại từ Việt Nam thời trung đại

## 1. Nguồn tài liệu và công cụ

Ấn bản của **Phạm Văn Ánh**. Tệp nguồn được cấp cho nhóm là `raw_data/Thể loại từ VN thời trung đại - Phạm Văn Ánh.pdf`.

PDF scan 645 trang. Xử lý phần tuyển dịch, trang sách 127–540 (PDF 134–547). Lớp văn bản không giữ đầy đủ chữ Hán. PDF 378–380 chứa bốn bài chỉ in phiên âm Nôm. PDF 545–547 là bảng tra từ điệu. Hai khoảng này có OCR nhưng được loại khỏi bước dóng hàng. Phần khuyết được ghi trong [thống kê nguồn](../docs/2_THONG_KE_BO_SUNG.md).

**Khối lượng xử lý** gồm 414 trang OCR và 408 trang đầu vào dóng hàng. Nhóm dùng PyMuPDF để kết xuất PNG 300 DPI, OpenCV/Pillow để tiền xử lý và PaddleOCR phồn thể (`chinese_cht`) cùng VietOCR (`vgg_transformer`) cho OCR đã lưu. Python làm sạch, dóng hàng và xuất Excel OpenXML.

## 2. Thống kê và tự kiểm tra

| Chỉ số | Số lượng |
| --- | ---: |
| Cặp nội dung, không tính tiêu đề | **1.995** |
| Dòng tiêu đề bài | 175 |
| Tổng dòng trong TSV và dữ liệu Excel | 2.170 |
| Dòng Hán trong [han.txt](03_text_sach/han.txt), gồm tiêu đề | 2.170 |
| Dòng Việt trong [viet.txt](03_text_sach/viet.txt), gồm tiêu đề | 2.170 |
| Cặp nội dung có dịch nghĩa hoặc dịch thơ | 1.995 |
| Dòng nội dung có cờ QA tự động | 66/1.995 (3,31%) |

[TSV](04_dong_hang/VPO_02_parallel.tsv) và sheet `DONG_HANG` của [Excel](04_dong_hang/VPO_02_parallel.xlsx) khớp từng ô. Sheet `THONG_KE` ghi số liệu tổng hợp. Hai tệp văn bản sạch dùng UTF-8 NFC và khớp từng dòng với TSV. `viet.txt` lấy dịch nghĩa trước, sau đó đến dịch thơ và dịch âm. [Báo cáo QA](04_dong_hang/qa_report.json) ghi 0 dòng thiếu vế, 0 lỗi định dạng và 0 cờ sót ký hiệu chú thích. Cờ độ dài và lệch số đếm giúp chọn dòng đối soát. Tỷ lệ sai ngữ nghĩa cần được đánh giá trên mẫu đối chiếu với bản in.

## 3. Phương pháp theo mục 9 của hướng dẫn

1. **Lý do chọn.** Tách theo bài và khối phiên âm, dịch nghĩa, dịch theo nguyên điệu vì nguyên văn và các bản dịch thường không nằm trên cùng trang.
2. **Đầu vào và đầu ra.** Ảnh PDF và JSON OCR theo trang là đầu vào. Cắt vùng đầu trang, nhận diện đường kẻ chú thích và phân đoạn tác phẩm xuyên trang. Dóng thơ theo thứ tự và tín hiệu ngữ âm. Dịch theo nguyên điệu được lưu trong cột Dịch thơ. Đầu ra là bảng bốn cột Hán, Dịch âm, Dịch nghĩa, Dịch thơ và hai tệp văn bản sạch.
3. **Cách kiểm chứng.** So từng ô của TSV với Excel, so văn bản sạch theo dòng và kiểm tra cờ trong báo cáo QA. Dùng ảnh scan để đối chiếu các trường hợp nghi lệch.
4. **Rủi ro và phương án dự phòng.** Tiêu đề và chú thích có thể trộn vào nội dung khi OCR sai. Rà theo ảnh và ranh giới từng bài. Khi bản in chỉ khuyết một phần, dóng phần còn đủ căn cứ và đánh dấu chữ khuyết đã nhận diện bằng mã giữ chỗ. Đánh dấu chữ Hán không đọc được bằng `[MASK]`.
5. **Khả năng tái lập.** Từ thư mục gốc, giữ OCR đã lưu trong `02_ocr_tho` và cấu hình trong `config`. Cài `requirements.txt` nếu cần, rồi chạy hai lệnh sau. Chạy lại OCR từ ảnh cần các mô hình OCR như mô tả ở [README gốc](../README.md).

```powershell
python -X utf8 main.py align --book VPO_02
python -X utf8 main.py validate
```
