import streamlit as st
from rembg import remove
from PIL import Image
import io

import utils.transport
import utils.session
st.title("Image Compressor")

st.write("Upload an image and compress it to reduce file size.")

uploaded_file = st.file_uploader("Choose an image", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    input_image = Image.open(uploaded_file)

    st.subheader("Original Image")
    st.image(input_image)

    original_size = len(uploaded_file.getvalue())
    st.write("Original size:", round(original_size / 1024, 2), "KB")

    quality = st.slider("Compression Quality", 10, 100, 50)

    if st.button("Compress Image"):
        buf = io.BytesIO()

        # Convert to RGB in case image has transparency (needed for JPEG)
        rgb_image = input_image.convert("RGB")
        rgb_image.save(buf, format="JPEG", quality=quality)

        compressed_size = buf.tell()

        st.subheader("Compressed Image")
        st.image(buf.getvalue())

        st.write("Compressed size:", round(compressed_size / 1024, 2), "KB")
        st.write("Reduced by:", round(100 - (compressed_size / original_size * 100), 2), "%")

        st.download_button(
            label="Download Compressed Image",
            data=buf.getvalue(),
            file_name="compressed_image.jpg",
            mime="image/jpeg"
        )

