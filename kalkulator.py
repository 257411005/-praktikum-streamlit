import streamlit as st
st.title("Kalkulator Sederhana")
st.write("Masukkan dua angka dan pilih operasi matematika.")
angka1 = st.number_input("Masukkan Angka Pertama", value=0.0)
angka2 = st.number_input("Masukkan Angka Kedua", value=0.0)
operasi = st.selectbox(
    "Pilih Operasi",
    ["+", "-", "x", ":", "pangkat"]
)
if st.button("Hitung"):
    if operasi == "+":
        hasil = angka1 + angka2
        st.success(f"Hasil: {hasil}")
    elif operasi == "-":
        hasil = angka1 - angka2
        st.success(f"Hasil: {hasil}")
    elif operasi == "x":
        hasil = angka1 * angka2
        st.success(f"Hasil: {hasil}")
    elif operasi == ":":
        if angka2 == 0:
            st.error("Pembagian dengan nol tidak diperbolehkan!")
        else:
            hasil = angka1 / angka2
            st.success(f"Hasil: {hasil}")
    elif operasi == "pangkat":
        hasil = angka1 ** angka2
        st.success(f"Hasil: {hasil}")
