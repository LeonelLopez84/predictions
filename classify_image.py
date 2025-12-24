import tensorflow as tf
from tensorflow.keras.applications import ResNet50
from tensorflow.keras.applications.resnet50 import decode_predictions, preprocess_input

import streamlit as st

import numpy as np
from PIL import Image

model = ResNet50(include_top=True, weights="imagenet")

def classify_image(image):
    img = np.array(image)
    img = np.expand_dims(img, axis=0)
    img = preprocess_input(img)
    img = tf.keras.preprocessing.image.smart_resize(img, size=(224, 224))
    preds = model.predict(img)

    _, class_name, pred_probability = decode_predictions(preds, top=1)[0][0]

    pred_probability = round(float(pred_probability), 4)

    return class_name, pred_probability


# Upload the image
st.title("Image Classification")
# 1. Componente para subir la imagen
uploaded_file = st.file_uploader("Elige una imagen...", type=["jpg", "png", "jpeg"])

if uploaded_file is not None:
    # 2. Abrir la imagen con PIL
    image = Image.open(uploaded_file)
    
    # 3. Mostrar la imagen en la UI
    st.image(image, caption='Imagen cargada', use_column_width=True)
    
    st.write("Analizando...")
    
    # 4. Hacer la predicción
    label, probability = classify_image(image)
    
    # 5. Imprimir resultados en la UI
    st.success(f"Predicción: {label}")
    st.info(f"Probabilidad: {probability * 100:.2f}%")