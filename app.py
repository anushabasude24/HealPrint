import streamlit as st
import cv2
import numpy as np

st.title("HealPrint: AI Health Scanner 🩺")
st.write("Upload an image and get simple AI-based brightness analysis!")

uploaded_file = st.file_uploader("Upload an Image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    image = cv2.imdecode(file_bytes, 1)
    st.image(image, channels="BGR", caption="Uploaded Image")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)

    if brightness > 150:
        result = "High brightness: Healthy glow or bright lighting."
    elif brightness > 100:
        result = "Medium brightness: Normal skin tone detected."
    else:
        result = "Low brightness: Low light or dull appearance."

    st.success(result)
