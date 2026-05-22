import gradio as gr
from theme import custom_theme, custom_css
from tabs.home import create_home_tab
from tabs.diagnosis import create_diagnosis_tab
from tabs.library import create_library_tab

with gr.Blocks(theme=custom_theme, css=custom_css, title="Hệ Thống Chẩn Đoán Bệnh Lúa YOLOv12-BiFormer") as app:
    with gr.Tabs():
        create_home_tab()
        create_diagnosis_tab()
        create_library_tab()

if __name__ == "__main__":
    app.launch()