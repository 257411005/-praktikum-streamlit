import streamlit as st
st.title("Aplikasi Profil Mahasiswa")
st.write("Silakan isi data diri Anda di bawah ini.")
nama = st.text_input("Masukkan Nama")
nim = st.text_input("Masukkan NIM")
prodi = st.selectbox(
    "Pilih Program Studi",
    ["Sains Data", "Informatika", "Teknologi Pangan", "Bioteknologi", "Ilmu Lingkungan"]
)
st.subheader("Hasil Profil Mahasiswa")
col1, col2, col3 = st.columns(3)
with col1:
    st.metric(label="Nama", value=nama if nama else "-")
with col2:
    st.metric(label="NIM", value=nim if nim else "-")
with col3:
    st.metric(label="Program Studi", value=prodi)