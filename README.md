# VSL Dataset - Hard Cut Detection & Video Splitter

Bộ công cụ hỗ trợ tiền xử lý dữ liệu video cho dự án Ngôn ngữ ký hiệu tiếng Việt (VSL). Hệ thống sử dụng phương pháp Frame Differencing để phát hiện các đoạn video bị lỗi ghép cảnh (Hard cut) giữa góc máy trực diện (Front View) và góc máy nghiêng (Side View), sau đó tự động cắt và phân loại.

## 📁 Cấu trúc thư mục

- `find.py`: Thuật toán quét và đo chênh lệch pixel (`cv2.absdiff`) để tìm đỉnh chóp (peak) cắt cảnh. Xuất ra danh sách các video tình nghi.
- `push.py`: Đọc file danh sách (CSV) đã được chốt, tự động cắt video làm 2 phần (Front View giữ nguyên tên, Side View thêm hậu tố `_side`) và xuất ra thư mục an toàn.
- `DS video dài bất thường - Sheet1.csv`: Danh sách video thô đầu vào.
- `manual.csv`: File dữ liệu đã qua cross-check thủ công.

## ⚙️ Cài đặt (Installation)

Cài đặt các thư viện phụ thuộc thông qua pip:

`pip install -r requirements.txt`

## 🚀 Hướng dẫn sử dụng (Usage)

**Bước 1: Quét phát hiện điểm cắt (Hard Cut Detection)**
Mở file `find.py`, cập nhật lại biến `thu_muc_tong` trỏ đến thư mục chứa video thô của bạn. Sau đó chạy lệnh:
`python find.py`
*Kết quả sẽ trả về file `manifest_goc_pixel_diff.csv` chứa tọa độ thời gian bị cắt ghép.*

**Bước 2: Cắt và xuất video (Video Splitter)**
Sau khi đã kiểm tra thủ công và chốt danh sách trong file `manual.csv`, mở file `push.py` và cập nhật đường dẫn `thu_muc_video_goc` cùng `thu_muc_xuat_ket_qua`. Chạy lệnh:
`python push.py`
*Hệ thống sẽ không ghi đè file gốc mà xuất các video đã cắt sang thư mục đệm để đảm bảo an toàn dữ liệu.*