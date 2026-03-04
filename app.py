import streamlit as st
from PIL import Image, ImageDraw, ImageFont
import io

st.title("📸 專業浮水印相機")

# --- 1. 使用者控制區 ---
watermark_text = st.text_input("輸入浮水印文字：", "預設文字")

col1, col2, col3 = st.columns(3)
with col1:
    # 讓使用者自己調大小，預設設為 50
    font_size_input = st.slider("字體大小", 10, 300, 50)
with col2:
    # 顏色選擇
    text_color = st.color_picker("顏色", "#FFFFFF")
with col3:
    # 透明度
    opacity = st.slider("透明度", 0, 255, 200)

# --- 2. 拍照功能 ---
img_file = st.camera_input("拍照")

if img_file and watermark_text:
    base_image = Image.open(img_file).convert("RGBA")
    txt_layer = Image.new("RGBA", base_image.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(txt_layer)
    width, height = base_image.size
    
    # --- 3. 字體處理 (關鍵：粗體) ---
    # 如果你有上傳粗體字體檔 (例如 SourceHanSans-Bold.ttf)，請改下面檔名
    try:
        # 這裡指定你的字體檔案名稱
        font = ImageFont.truetype("SourceHanSans.ttf", font_size_input)
        # 如果 PIL 版本夠新，有些字體支援直接加 stroke (描邊) 來顯粗
        stroke_width = 2 
    except:
        font = ImageFont.load_default()
        stroke_width = 0
        st.warning("請確保 GitHub 上有字體檔，否則無法變更大小與粗體")

    # 計算位置
    margin = 40
    left, top, right, bottom = draw.textbbox((0, 0), watermark_text, font=font)
    text_w = right - left
    text_h = bottom - top
    
    # 轉顏色格式
    r, g, b = int(text_color[1:3], 16), int(text_color[3:5], 16), int(text_color[5:7], 16)
    
    # 繪製文字 (加上 stroke_width 會讓字體看起來更粗)
    draw.text(
        (width - text_w - margin, height - text_h - margin), 
        watermark_text, 
        font=font, 
        fill=(r, g, b, opacity),
        stroke_width=stroke_width, # 這行會增加粗度
        stroke_fill=(r, g, b, opacity)
    )

    # 合成並顯示
    finished_img = Image.alpha_composite(base_image, txt_layer).convert("RGB")
    st.image(finished_img)
    
    # 下載按鈕... (維持原樣)
