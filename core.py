import cv2
import os
import time
import pandas as pd
import gradio as gr
from ultralytics import YOLO
from config import MODEL_PATH, EXPORT_DIR, IMG_SUBDIR, LBL_SUBDIR

os.makedirs(IMG_SUBDIR, exist_ok=True)
os.makedirs(LBL_SUBDIR, exist_ok=True)

# Load mô hình YOLOv12-BiFormer mới của Lương
try:
    model = YOLO(MODEL_PATH)
except Exception as e:
    print(f"Warning: Không thể load mô hình từ {MODEL_PATH}. Vui lòng kiểm tra lại file weight. Chi tiết lỗi: {e}")
    model = None

def run_inference(input_img):
    if input_img is None:
        return None, None, gr.update(choices=[], value=[]), [], None
        
    if model is None:
        df_error = pd.DataFrame([{"Lỗi": "Mô hình chưa được tải (Thiếu file best.pt)"}])
        return input_img, df_error, gr.update(choices=[], value=[]), [], input_img

    results = model.predict(input_img, imgsz=640, conf=0.25)[0]
    
    model_names = model.names 
    detected_items = []
    yolo_data = []
    
    if len(results.boxes) == 0:
        df_table = pd.DataFrame([{"Loại Bệnh": "🌱 Khỏe mạnh (Healthy)", "Độ tin cậy": "100%"}])
        return (
            input_img, 
            df_table, 
            gr.update(choices=["Không có bệnh (Ảnh Nền)"], value=["Không có bệnh (Ảnh Nền)"]), 
            [], 
            input_img
        )

    annotated_img = results.plot()
    
    for box in results.boxes:
        cls_id = int(box.cls[0])
        label = model_names[cls_id] 
        conf = float(box.conf[0])
        xywhn = box.xywhn[0].tolist()
        
        yolo_line = f"{cls_id} {xywhn[0]:.6f} {xywhn[1]:.6f} {xywhn[2]:.6f} {xywhn[3]:.6f}"
        display_text = f"{label} ({conf*100:.1f}%)"
        
        detected_items.append(display_text)
        yolo_data.append({
            "text": display_text, 
            "yolo_line": yolo_line, 
            "label": label, 
            "conf": conf
        })

    df_table = pd.DataFrame([
        {"Loại Bệnh": item['label'], "Độ tin cậy": f"{item['conf']*100:.2f}%"} 
        for item in yolo_data
    ])
    
    return annotated_img, df_table, gr.update(choices=detected_items, value=detected_items), yolo_data, input_img

def export_selected(img_input, selected_texts, all_yolo_data):
    if img_input is None:
        return "⚠️ Không có ảnh đầu vào!"
    
    timestamp = int(time.time())
    img_name = f"rice_bif_{timestamp}.jpg"
    lbl_name = f"rice_bif_{timestamp}.txt"
    
    cv2.imwrite(os.path.join(IMG_SUBDIR, img_name), cv2.cvtColor(img_input, cv2.COLOR_RGB2BGR))
    
    if not all_yolo_data:
        with open(os.path.join(LBL_SUBDIR, lbl_name), 'w') as f:
            f.write("")
        return f"🌱 Đã lưu thành công Lá Khỏe Mạnh (Ảnh Nền trống nhãn) vào {EXPORT_DIR}!"
    
    if not selected_texts:
        return "⚠️ Ảnh có vết bệnh, vui lòng chọn ít nhất một nhãn để lưu!"
        
    final_labels = [item['yolo_line'] for item in all_yolo_data if item['text'] in selected_texts]
    
    with open(os.path.join(LBL_SUBDIR, lbl_name), 'w') as f:
        f.write("\n".join(final_labels))
        
    return f"✅ Đã lưu thành công mẫu ảnh bệnh chọn lọc vào {EXPORT_DIR}!"
    # Bây giờ, để tôi có thể xây dựng thêm trang "Giới thiệu" (About) cho đồ án, bạn vui lòng cung cấp thông tin chi tiết của 4 thành viên trong nhóm nhé (ví dụ: Họ tên, Mã số sinh viên, Vai trò trong đồ án,...)?
