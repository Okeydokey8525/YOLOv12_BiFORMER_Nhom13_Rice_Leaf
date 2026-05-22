import os

# --- CẤU HÌNH HỆ THỐNG ---
MODEL_PATH = 'best.pt' 
EXPORT_DIR = 'Dataset_Rice_Final'
IMG_SUBDIR = os.path.join(EXPORT_DIR, 'images')
LBL_SUBDIR = os.path.join(EXPORT_DIR, 'labels')

# Cập nhật cấu hình mới: Chỉ còn 4 lớp bệnh chính thức
CLASS_NAMES = ["Leaf_Blast", "BLB", "Sheath_Blight", "Brown_Spot"]
