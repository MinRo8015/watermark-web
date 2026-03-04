import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

# 設定網頁標題
st.title("📸 快速浮水印工具")

# --- 1. 使用者輸入區 ---
watermark_text = st.text_input("1. 請輸入浮水印文字：", "測試文字")
font_size_input = st.slider("2. 調整字體大小", min_value=10, max_value=250, value=60)

# --- 2. 拍照功能 ---
img_file = st.camera_input("3. 點擊拍照")

if img_file and watermark_text:
    # 讀取照片並轉為含透明度格式
    base_image = Image.open(img_file).convert("RGBA")
    
    # 建立透明層
    txt_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(txt_layer)
    width, height = base_image.size
    
    # 載入字體
    try:
        font = ImageFont.truetype("SourceHanSans.ttf", font_size_input)
    except:
        font = ImageFont.load_default()
        st.warning("⚠️ 找不到字體檔，請確認 GitHub 上的檔名。")

    # 計算文字位置 (右下角)
    margin = 30
    left, top, right, bottom = draw.textbbox((0, 0), watermark_text, font=font)
    text_w = right - left
    text_h = bottom - top
    
    # 在照片上畫黑色文字 (0, 0, 0) 代表黑色，255 代表完全不透明
    draw.text(
        (width - text_w - margin, height - text_h - margin), 
        watermark_text, 
        font=font, 
        fill=(0, 0, 0, 255) 
    )

    # 合成圖片並存為 RGB
    finished_img = Image.alpha_composite(base_image, txt_layer).convert("RGB")

    # --- 3. 顯示與下載 ---
    st.image(finished_img, caption="預覽結果")
    
    buf = io.BytesIO()
    finished_img.save(buf, format="JPEG")
    st.download_button(
        label="💾 下載照片",
        data=buf.getvalue(),
        file_name="watermarked_photo.jpg",
        mime="image/jpeg"
    )
