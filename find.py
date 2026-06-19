import os
import cv2
import csv

def phat_hien_dinh_chop_pixel(video_path, nguong_cat_canh=4.0, bo_qua_giay_dau=0.5):
    """
    Thuật toán gốc: Đo chênh lệch ma trận Pixel giữa 2 khung hình liên tiếp.
    """
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return [], 0.0, 0.0

    fps = cap.get(cv2.CAP_PROP_FPS)
    tong_so_frame = cap.get(cv2.CAP_PROP_FRAME_COUNT)
    thoi_luong_tong = round(tong_so_frame / fps, 2) if fps > 0 else 0.0

    ret, prev_frame = cap.read()
    if not ret:
        return [], thoi_luong_tong, 0.0

    prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)
    tong_pixel = len(prev_gray) * len(prev_gray[0])

    max_chenh_lech = 0
    thoi_diem_cat = 0
    so_thu_tu_frame = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        so_thu_tu_frame += 1
        thoi_gian_giay = so_thu_tu_frame / fps
        curr_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        if thoi_gian_giay >= bo_qua_giay_dau:
            diff = cv2.absdiff(curr_gray, prev_gray)
            chenh_lech_trung_binh = cv2.sumElems(diff)[0] / tong_pixel
            
            if chenh_lech_trung_binh > max_chenh_lech:
                max_chenh_lech = chenh_lech_trung_binh
                thoi_diem_cat = thoi_gian_giay
                
        prev_gray = curr_gray

    cap.release()
    
    if max_chenh_lech > nguong_cat_canh:
        return [round(thoi_diem_cat, 2)], thoi_luong_tong, max_chenh_lech
        
    return [], thoi_luong_tong, max_chenh_lech

def quet_107_video_bang_pixel_diff(file_danh_sach_csv, thu_muc_input, file_csv_output):
    print(f"🚀 Bắt đầu đo chênh lệch Pixel cho 107 video từ: {file_danh_sach_csv}\n")
    
    danh_sach_tinh_nghi = []
    try:
        with open(file_danh_sach_csv, mode='r', encoding='utf-8-sig') as f:
            for row in csv.reader(f):
                if row and row[0].strip():
                    ten_file = row[0].strip()
                    if not ten_file.endswith(".mp4"): ten_file += ".mp4"
                    danh_sach_tinh_nghi.append(ten_file)
    except FileNotFoundError:
        print("❌ Lỗi: Không tìm thấy file danh sách CSV gốc.")
        return

    with open(file_csv_output, mode='w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        # Thêm cột Đỉnh chóp Pixel để cậu soi số liệu thực tế
        writer.writerow(['Tên Video', 'Phân loại', 'Thời điểm cắt (giây)', 'Tổng thời lượng (giây)', 'Đỉnh chóp Pixel'])
        
        so_luong_da_view = 0
        
        for ten_file in danh_sach_tinh_nghi:
            duong_dan = os.path.join(thu_muc_input, ten_file)
            if not os.path.exists(duong_dan):
                continue
                
            cac_moc_thoi_gian, thoi_luong, max_diff = phat_hien_dinh_chop_pixel(duong_dan)
            
            if cac_moc_thoi_gian:
                phan_loai = "Nhiều View"
                so_luong_da_view += 1
                chuoi_thoi_gian = " | ".join(str(x) for x in cac_moc_thoi_gian)
                print(f" 🎯 [Nhiều View] {ten_file} - Lệch: {max_diff:.2f} -> Cắt tại: {chuoi_thoi_gian}s")
            else:
                phan_loai = "1 View"
                chuoi_thoi_gian = ""
                print(f" 🟢 [1 View] {ten_file} - Lệch cao nhất: {max_diff:.2f}")
                
            writer.writerow([ten_file, phan_loai, chuoi_thoi_gian, thoi_luong, round(max_diff, 2)])
            
    print("\n==================================================")
    print(f"✅ Hoàn tất! Phát hiện {so_luong_da_view} video vượt ngưỡng pixel.")
    print(f"📁 Kết quả chi tiết lưu tại: {file_csv_output}")
    print("==================================================")

# --- THỰC THI ---
file_danh_sach = "DS video dài bất thường - Sheet1.csv" 
thu_muc_tong = r"D:\Data_Train_Model\cut_labels\split_variants" 
file_xuat_ra = "manifest_goc_pixel_diff.csv"

quet_107_video_bang_pixel_diff(file_danh_sach, thu_muc_tong, file_xuat_ra)