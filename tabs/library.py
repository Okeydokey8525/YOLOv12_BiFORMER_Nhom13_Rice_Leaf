import gradio as gr

def create_library_tab():
    with gr.Tab("📚 Thư Viện Bệnh Hại"):
        gr.Markdown("### 🌿 Cẩm nang khoa học: Nhận biết và Phòng trừ 4 loại bệnh thường gặp trên lúa")
        
        with gr.Row():
            with gr.Column():
                gr.HTML(
                    '''
                    <div class="disease-card">
                        <div class="disease-title">1. Bệnh Đạo Ôn (Leaf Blast)</div>
                        <p><span class="symptom-title">🔬 Triệu chứng nhận biết:</span> Vết bệnh lúc đầu là những chấm nhỏ màu xanh xám, sau đó lớn lên có hình thoi (mắt én), mép màu nâu đỏ, tâm màu xám trắng. Các vết bệnh có thể liên kết lại làm toàn bộ lá bị cháy khô.</p>
                        <div style="margin-top: 10px;">
                            <span class="treatment-title">🛡️ Biện pháp phòng trừ:</span>
                            <ul style="margin-top: 5px; padding-left: 20px;">
                                <li><strong>Sinh học/Canh tác:</strong> Vệ sinh đồng ruộng, dọn sạch tàn dư vụ trước. Bón phân N-P-K cân đối, tuyệt đối không bón thừa phân đạm. Sử dụng nấm đối kháng Trichoderma nếu có điều kiện.</li>
                                <li><strong>Hóa học:</strong> Sử dụng các loại thuốc đặc trị có hoạt chất Tricyclazole, Isoprothiolane hoặc Fenoxanil ngay khi bệnh chớm xuất hiện.</li>
                            </ul>
                        </div>
                    </div>
                    '''
                )
                
                gr.HTML(
                    '''
                    <div class="disease-card">
                        <div class="disease-title">2. Bệnh Bạc Lá Vi Khuẩn (BLB - Bacterial Leaf Blight)</div>
                        <p><span class="symptom-title">🔬 Triệu chứng nhận biết:</span> Vết bệnh thường bắt đầu từ chóp lá hoặc mép lá, sau đó lan dần xuống dọc theo gân lá tạo thành những vệt sọc màu vàng tới trắng xám. Ranh giới giữa mô khỏe và mô bệnh rõ rệt, có đường gợn sóng.</p>
                        <div style="margin-top: 10px;">
                            <span class="treatment-title">🛡️ Biện pháp phòng trừ:</span>
                            <ul style="margin-top: 5px; padding-left: 20px;">
                                <li><strong>Sinh học/Canh tác:</strong> Gieo cấy giống có khả năng chống chịu bệnh. Tránh bón thúc đạm muộn. Rút nước, phơi ruộng để kìm hãm sự lây lan của vi khuẩn trong nước.</li>
                                <li><strong>Hóa học:</strong> Sử dụng các loại thuốc sát khuẩn gốc đồng (Copper), hoặc các hoạt chất như Bismerthiazol, Bronopol, Streptomycin.</li>
                            </ul>
                        </div>
                    </div>
                    '''
                )
                
            with gr.Column():
                gr.HTML(
                    '''
                    <div class="disease-card">
                        <div class="disease-title">3. Bệnh Khô Vằn (Sheath Blight)</div>
                        <p><span class="symptom-title">🔬 Triệu chứng nhận biết:</span> Bệnh thường phát sinh ở các bẹ lá sát mặt nước. Vết bệnh hình bầu dục, lúc đầu có màu xanh lục sẫm, sau chuyển sang màu xám nhạt, xung quanh có viền nâu. Các vết bệnh liên kết thành mảng lớn vằn vện như da hổ.</p>
                        <div style="margin-top: 10px;">
                            <span class="treatment-title">🛡️ Biện pháp phòng trừ:</span>
                            <ul style="margin-top: 5px; padding-left: 20px;">
                                <li><strong>Sinh học/Canh tác:</strong> Sạ lúa với mật độ vừa phải. Quản lý nước hợp lý, tránh ngập sâu và ẩm độ cao liên tục. Luân canh với cây trồng khác họ (nếu cần).</li>
                                <li><strong>Hóa học:</strong> Phun thuốc có hoạt chất Validamycin, Hexaconazole hoặc Azoxystrobin khi tỷ lệ bệnh đạt mức ngưỡng phòng trừ.</li>
                            </ul>
                        </div>
                    </div>
                    '''
                )
                
                gr.HTML(
                    '''
                    <div class="disease-card">
                        <div class="disease-title">4. Bệnh Đốm Nâu (Brown Spot)</div>
                        <p><span class="symptom-title">🔬 Triệu chứng nhận biết:</span> Vết bệnh trên lá có hình tròn hoặc bầu dục, màu nâu sẫm, kích thước như hạt vừng. Tâm vết bệnh có thể có màu xám hoặc trắng. Thường xuất hiện nhiều trên lúa gieo cấy ở đất nghèo dinh dưỡng, thiếu nước.</p>
                        <div style="margin-top: 10px;">
                            <span class="treatment-title">🛡️ Biện pháp phòng trừ:</span>
                            <ul style="margin-top: 5px; padding-left: 20px;">
                                <li><strong>Sinh học/Canh tác:</strong> Cải tạo đất, tăng cường bón phân hữu cơ và phân lân, kali để tăng sức đề kháng. Giữ mực nước ruộng phù hợp, không để ruộng bị khô hạn lâu ngày.</li>
                                <li><strong>Hóa học:</strong> Xử lý hạt giống trước khi gieo. Phun thuốc chứa hoạt chất Propiconazole, Difenoconazole hoặc Mancozeb khi bệnh có dấu hiệu lây lan mạnh.</li>
                            </ul>
                        </div>
                    </div>
                    '''
                )
