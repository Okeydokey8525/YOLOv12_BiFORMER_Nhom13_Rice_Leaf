import gradio as gr

# Sử dụng theme tone màu nông nghiệp (Xanh lá) kết hợp phong cách hiện đại
custom_theme = gr.themes.Soft(
    primary_hue="emerald",
    secondary_hue="green",
    neutral_hue="stone",
).set(
    button_primary_background_fill="*primary_600",
    button_primary_background_fill_hover="*primary_500",
)

custom_css = """
.disease-card {
    border: 1px solid #4ade80;
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 20px;
    background-color: #f0fdf4;
    box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1), 0 2px 4px -1px rgb(0 0 0 / 0.06);
    transition: transform 0.2s ease-in-out;
}
.disease-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 15px -3px rgb(0 0 0 / 0.1), 0 4px 6px -2px rgb(0 0 0 / 0.05);
}
.disease-card p, .disease-card li {
    color: #000000;
}
.disease-card * {
    color: #000000 !important;
}
.disease-card .disease-title {
    color: #166534 !important;
}
.disease-card .symptom-title,
.disease-card .treatment-title {
    color: #047857 !important;
}
.disease-card a {
    color: #064e3b !important;
}
.disease-title {
    color: #166534;
    font-size: 1.6em;
    font-weight: 700;
    margin-bottom: 15px;
    border-bottom: 2px solid #bbf7d0;
    padding-bottom: 8px;
}
.symptom-title {
    color: #047857;
    font-weight: 600;
    font-size: 1.1em;
}
.treatment-title {
    color: #047857;
    font-weight: 600;
    font-size: 1.1em;
}
.hero-banner {
    background: linear-gradient(135deg, #16a085 0%, #27ae60 100%);
    color: white;
    padding: 40px 20px;
    border-radius: 16px;
    text-align: center;
    margin-bottom: 30px;
    box-shadow: 0 4px 20px rgba(46, 204, 113, 0.4);
}
.hero-title {
    font-size: 2.8em;
    font-weight: 800;
    margin-bottom: 15px;
    color: white;
    text-shadow: 0 2px 4px rgba(0,0,0,0.1);
}
.hero-subtitle {
    font-size: 1.3em;
    opacity: 0.95;
    font-weight: 300;
}
.section-title {
    color: #166534;
    font-weight: 700;
    font-size: 1.4em;
}
"""
