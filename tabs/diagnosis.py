import gradio as gr
from core import run_inference, export_selected

def create_diagnosis_tab():
    with gr.Tab("🔍 Chẩn Đoán & Số Hóa Dữ Liệu"):
        gr.Markdown("### 📸 Tải ảnh lá lúa lên để AI phân tích và trích xuất dữ liệu gắn nhãn")
        
        with gr.Row():
            with gr.Column(scale=1):
                img_input = gr.Image(type="numpy", label="Ảnh gốc đầu vào")
                btn_run = gr.Button("🚀 Phân Tích Hình Ảnh", variant="primary", size="lg")
            
            with gr.Column(scale=1):
                img_output = gr.Image(type="numpy", label="Kết quả nhận diện (Bounding Boxes)")
                
        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("<p class='section-title'>📊 Bảng Phân Tích Độ Tin Cậy</p>")
                df_output = gr.Dataframe(headers=["Loại Bệnh", "Độ tin cậy"], interactive=False)
            
            with gr.Column(scale=1):
                gr.Markdown("<p class='section-title'>💾 Công cụ Số hóa Dữ liệu (Export)</p>")
                checkbox_labels = gr.CheckboxGroup(label="Kiểm duyệt nhãn (Chọn các vết bệnh chính xác để lưu vào Dataset)")
                btn_export = gr.Button("⬇️ Xuất Dữ Liệu Chuẩn YOLO", variant="secondary")
                txt_export_msg = gr.Textbox(label="Trạng thái lưu", interactive=False)
                
        # Ẩn các state variables dùng để trung chuyển dữ liệu giữa các hàm
        yolo_data_state = gr.State([])
        raw_img_state = gr.State(None)
        
        # Khai báo Event Listeners
        btn_run.click(
            fn=run_inference,
            inputs=img_input,
            outputs=[img_output, df_output, checkbox_labels, yolo_data_state, raw_img_state]
        )
        
        btn_export.click(
            fn=export_selected,
            inputs=[raw_img_state, checkbox_labels, yolo_data_state],
            outputs=txt_export_msg
        )
