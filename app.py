import streamlit as st
import qrcode
from io import BytesIO

st.set_page_config(page_title="QR Code Generator", page_icon="🎫")
st.title("QR Code Generator")

teks = st.text_input("Masukin teks atau link")
col1, col2 = st.columns(2)
warna = col1.color_picker("Warna QR", "#000000")
latar = col2.color_picker("Warna latar", "#FFFFFF")

if teks:
    qr = qrcode.QRCode(box_size=10, border=4)
    qr.add_data(teks)
    qr.make(fit=True)
    img = qr.make_image(fill_color=warna, back_color=latar)

    buf = BytesIO()
    img.save(buf, format="PNG")

    st.image(buf.getvalue())
    st.download_button("Download PNG", buf.getvalue(), "qrcode.png", "image/png")
else:
    st.info("Ketik teks atau link di atas, QR muncul di sini.")