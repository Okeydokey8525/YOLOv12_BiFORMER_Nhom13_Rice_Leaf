import gradio as gr

def create_home_tab():
    with gr.Tab("🏠 Trang Chủ"):
        gr.HTML(
            '''
            <div class="hero-banner">
                <div class="hero-title">🌾 Nhận Diện Bệnh Lá Lúa Bằng Trí Tuệ Nhân Tạo</div>
                <div class="hero-subtitle">Giải pháp bảo vệ mùa màng ứng dụng công nghệ Thị giác Máy tính tiên tiến</div>
            </div>
            '''
        )
        
        with gr.Row():
            with gr.Column(scale=2):
                gr.Markdown(
                    """
                    ### 🌟 Về Dự Án
                    Đồ án **"Chuẩn đoán bệnh trên lá lúa bằng mô hình YOLOv12-BiFormer"** mang đến một giải pháp tự động, nhanh chóng và chính xác để phát hiện các loại bệnh phổ biến trên cây lúa. 
                    
                    Sự kết hợp giữa kiến trúc **YOLOv12** mạnh mẽ cùng cơ chế chú ý **BiFormer** (Bi-level Routing Attention) giúp mô hình đạt hiệu năng phát hiện vượt trội, kể cả với những đặc trưng bệnh có kích thước nhỏ hoặc bị che khuất trong điều kiện thực tế.
                    
                    ### 🎯 Tầm Quan Trọng
                    Lúa là cây lương thực quan trọng bậc nhất. Các bệnh hại như Đạo ôn, Bạc lá, Khô vằn, hay Đốm nâu nếu không được phát hiện và xử lý kịp thời có thể làm giảm năng suất nghiêm trọng, ảnh hưởng trực tiếp đến an ninh lương thực và thu nhập của bà con nông dân.
                    Hệ thống này giúp tự động hóa quá trình giám sát bệnh hại, cung cấp công cụ đắc lực hỗ trợ cho kỹ sư nông nghiệp và người dân.
                    
                    ### 🚀 Các Tính Năng Cốt Lõi:
                    - **Chẩn đoán Real-time:** Xử lý và nhận diện bệnh trực tiếp từ ảnh chụp.
                    - **Phân tích Đa lớp:** Xác định vị trí và độ tin cậy của 4 loại bệnh chính.
                    - **Số hóa Dữ liệu (Dataset Building):** Trích xuất dữ liệu, lưu trữ bounding box chuẩn YOLO để làm giàu kho dữ liệu AI, hỗ trợ làm sạch nhãn rác.
                    - **Cẩm nang Số:** Tra cứu kiến thức khoa học trực quan ngay trên hệ thống.
                    """
                )
            with gr.Column(scale=1):
                gr.Markdown("### 🤖 Về Mô Hình YOLOv12-BiFormer")
                gr.Markdown(
                    """
                    * **Kiến trúc Backbone tiên tiến:** Phát triển dựa trên YOLOv12, tối ưu hóa tốc độ suy luận (Inference Speed).
                    * **Cơ chế Attention BiFormer:** Cải thiện khả năng tập trung cục bộ và toàn cục, giúp mô hình bắt các vết bệnh mảnh và nhỏ tốt hơn các phiên bản trước.
                    * **Độ chính xác cao:** Được huấn luyện chuyên sâu cho 4 lớp bệnh nông nghiệp đặc thù.
                    """
                )
