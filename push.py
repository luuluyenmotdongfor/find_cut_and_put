import os
import cv2
import csv

def cat_video_thanh_2_view(file_csv, thu_muc_goc, thu_muc_dich):
    print(f"🚀 Bắt đầu quá trình cắt 28 video Nhiều View...")
    
    # Tạo thư mục đích nếu chưa có
    if not os.path.exists(thu_muc_dich):
        os.makedirs(thu_muc_dich)
        
    so_luong_da_cat = 0

    with open(file_csv, mode='r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Lọc ra những video thuộc nhóm Nhiều View hoặc được check thủ công
            if row.get('Phân loại') == 'Nhiều View' or row.get('check thủ công') == '1':
                ten_file = row['Tên Video'].strip()
                # Ép kiểu an toàn cho thời điểm cắt
                try:
                    thoi_diem_cat_giay = float(row['Thời điểm cắt (giây)'])
                except ValueError:
                    print(f"⚠️ Bỏ qua {ten_file} vì không có thời điểm cắt.")
                    continue

                duong_dan_goc = os.path.join(thu_muc_goc, ten_file)
                if not os.path.exists(duong_dan_goc):
                    print(f"❌ Không tìm thấy file: {duong_dan_goc}")
                    continue

                # Tạo tên file cho View 1 (giữ nguyên) và View 2 (thêm _side)
                duong_dan_view1 = os.path.join(thu_muc_dich, ten_file)
                ten_file_view2 = ten_file.replace(".mp4", "_side.mp4")
                duong_dan_view2 = os.path.join(thu_muc_dich, ten_file_view2)

                print(f"⏳ Đang xử lý: {ten_file} (Cắt tại {thoi_diem_cat_giay}s)")
                
                # --- TIẾN HÀNH CẮT BẰNG CV2 ---
                cap = cv2.VideoCapture(duong_dan_goc)
                fps = cap.get(cv2.CAP_PROP_FPS)
                width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
                height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
                
                # Setup định dạng xuất file
                fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                out1 = cv2.VideoWriter(duong_dan_view1, fourcc, fps, (width, height))
                out2 = cv2.VideoWriter(duong_dan_view2, fourcc, fps, (width, height))

                frame_count = 0
                cat_frame = int(thoi_diem_cat_giay * fps)

                while True:
                    ret, frame = cap.read()
                    if not ret:
                        break
                    
                    # Nửa đầu ghi vào View 1, nửa sau ghi vào View 2
                    if frame_count < cat_frame:
                        out1.write(frame)
                    else:
                        out2.write(frame)
                        
                    frame_count += 1

                cap.release()
                out1.release()
                out2.release()
                
                so_luong_da_cat += 1
                print(f"   ✅ Đã xuất: {ten_file} và {ten_file_view2}")

    print("\n==================================================")
    print(f"🎉 Hoàn tất! Đã cắt thành công {so_luong_da_cat} video.")
    print(f"📁 Hãy kiểm tra kết quả tại thư mục: {thu_muc_dich}")
    print("==================================================")


# --- THỰC THI ---
file_danh_sach = "manual.csv" # Đổi tên file CSV của cậu ở đây
thu_muc_video_goc = r"D:\Data_Train_Model\cut_labels\split_variants" 
thu_muc_xuat_ket_qua = r"D:\Data_Train_Model\cut_labels\Video_Da_Cat" # Thư mục đệm cực kỳ an toàn

cat_video_thanh_2_view(file_danh_sach, thu_muc_video_goc, thu_muc_xuat_ket_qua)