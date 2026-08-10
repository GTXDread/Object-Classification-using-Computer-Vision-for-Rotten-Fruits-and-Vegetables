import streamlit as st

def run():
    st.title("Fresh-Rotten Fruits and Vegetables Classification")
    
    st.markdown("Model ini dibuat dengan tujuan untuk memprediksi buah/sayuran segar sehingga jika terdapat buah/sayuran yang busuk, maka barang tersebut dapat segera dibuang dan tidak tercampur dengan stock barang yang segar")
    st.markdown("Dataset terdiri dari 10 class dengan jenis-jenis buah/sayuran seperti Apel, Pisang, Paprika, Timun, dan Kentang beserta tipe yang busuknya")

if __name__ == "__main__":
    run()