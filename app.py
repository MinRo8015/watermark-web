import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

# 設定網頁標題與圖示
st.set_page_config(page_title="快速浮水印相機", layout="centered")

st.title("📸 即時浮水印相機")
st.write("輸入文字後拍照，自動為您合成浮水印。")

# --- 1. 使用者輸入區 ---
with st.container():
    watermark_text = st.text_input("請輸入浮水印文字：", placeholder="例如：2026-03-04 台北")
    col1, col2 = st.columns(2)
    with col1:
        text_color = st.color_picker("文字顏色", "#FFFFFF")
    with col2:
        text_opacity = st.slider("透明度", 0, 255, 180)

# --- 2. 拍照功能 ---
# 在手機上這會直接開啟相機鏡頭
img_file = st.camera_input("點擊拍照")

if img_file and watermark_text:
    # 讀取圖片
    base_image = Image.open(img_file).convert("RGBA")
    txt_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))
    
    # 建立畫筆
    draw = ImageDraw.Draw(txt_layer)
    width, height = base_image.size
    
    # 計算字體大小 (依圖片寬度 4% 自動調整)
    font_size = int(width * 0.04)
    
    # 注意：在雲端環境需要指定中文字體，這裡假設你有一個 ttf 檔
    try:
        font = ImageFont.truetype("SourceHanSans.ttf", font_size)
    except:
        font = ImageFont.load_default()
        st.warning("目前使用系統預設字體，若要支援中文請掛載字體檔。")

    # 計算位置 (右下角)
    margin = 20
    # 取得文字長寬
    left, top, right, bottom = draw.textbbox((0, 0), watermark_text, font=font)
    text_w = right - left
    text_h = bottom - top
    
    # 繪製文字 (包含透明度)
    r, g, b = int(text_color[1:3], 16), int(text_color[3:5], 16), int(text_color[5:7], 16)
    draw.text((width - text_w - margin, height - text_h - margin), 
              watermark_text, font=font, fill=(r, g, b, text_opacity))

    # 合成圖片
    finished_img = Image.alpha_composite(base_image, txt_layer).convert("RGB")

    # --- 3. 顯示與下載 ---
    st.image(finished_img, caption="浮水印預覽")
    
    buf = io.BytesIO()
    finished_img.save(buf, format="JPEG")
    st.download_button(
        label="💾 下載這張照片",
        data=buf.getvalue(),
        file_name="watermarked_photo.jpg",
        mime="image/jpeg"
    )