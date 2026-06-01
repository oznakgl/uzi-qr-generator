import streamlit as st
import qrcode
from io import BytesIO
from PIL import Image

st.set_page_config(page_title="Uzi QR Generator", page_icon="🚀")

st.title("🚀 Uzi Karekod Oluşturucu")
st.write("Ozan kardeşim, oluşturmak istediğin metni veya linki aşağıya yaz.")

# Kullanıcı girişi
user_input = st.text_input("İçerik (Link, Metin, MAC Adresi vb.):", placeholder="https://www.siemens.com")

if user_input:
    # QR Kod oluşturma
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(user_input)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    
    # Görüntüyü Streamlit'te göstermek için hazırlama
    buf = BytesIO()
    img.save(buf, format="PNG")
    byte_im = buf.getvalue()
    
    st.image(byte_im, caption="Oluşturulan Karekod", use_column_width=True)
    
    # İndirme butonu
    st.download_button(
        label="📥 Karekodu İndir",
        data=byte_im,
        file_name="uzi_karekod.png",
        mime="image/png"
    )

st.divider()
st.info("Bu araç Uzi Pro V4.0 tarafından Ozan Akgül için özel olarak kodlanmıştır. 🦾")
