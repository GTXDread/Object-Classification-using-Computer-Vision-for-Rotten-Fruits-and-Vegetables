import streamlit as st
import tensorflow as tf
import matplotlib.pyplot as plt
import numpy as np
from tensorflow.keras.preprocessing.image import img_to_array

def run():
    st.title("Prediksi berdasarkan Gambar")
    model_mobilenet = tf.keras.models.load_model('./src/modelnet_image_classif.keras')
    image_inf = st.file_uploader(label='Gunakan format file .png atau .jpg')
    
    # Ubah image menjadi tensor sehingga dapat diprediksi model

    image_inf = tf.image.resize(image_inf, size=[160, 160])
    image_inf = img_to_array(image_inf)
    image_inf = np.array(image_inf)
    image_inf = np.expand_dims(image_inf, axis=0)
    
    st.image(image_inf)

    # Prediksi model dengan image yang telah diganti menjadi tensor

    y_pred_inf_proba = model_mobilenet.predict(image_inf, batch_size=10)
    y_pred_inf_cls = np.argmax(y_pred_inf_proba)
    class_names = ['FreshApple',
    'FreshBanana',
    'FreshCapsicum',
    'FreshCucumber',
    'FreshPotato',
    'RottenApple',
    'RottenBanana',
    'RottenCapsicum',
    'RottenCucumber',
    'RottenPotato']
    y_pred_class_name = class_names[np.argmax(y_pred_inf_proba[0])]
    
    st.write('Predicted Class Name: ', y_pred_class_name)

if __name__ == "__main__":
    run()