import streamlit as st
from PIL import Image

st.set_page_config(page_title="Image Uploader", layout="centered")

st.title("📸 Upload an Image")

# Upload image via file uploader (supports drag and drop too)
uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Convert to PIL Image object
    image = Image.open(uploaded_file)

    # Display the image in the UI
    st.image(image, caption="Uploaded Image", use_column_width=True)

    # You can now use the `image` object in your Python code
    st.success("Image uploaded successfully! Ready for processing.")
