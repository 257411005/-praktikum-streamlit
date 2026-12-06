
import streamlit as st

# Konfigurasi halaman
st.set_page_config(page_title="Kasir Kantin Kampus", page_icon="🍜")

# Inisialisasi session state
if "pesanan" not in st.session_state:
    st.session_state.pesanan = []

# Daftar menu dan harga
menu_harga = {
    "Nasi Goreng": 15000,
    "Mie Ayam": 12000,
    "Bakso": 13000,
    "Ayam Geprek": 18000,
    "Es Teh": 5000,
    "Jus Alpukat": 10000
}

# Judul aplikasi
st.title("🍜 Aplikasi Kasir Kantin Kampus")
st.caption("Aplikasi sederhana untuk mengelola pemesanan makanan dan minuman.")
st.write("Silakan masukkan pesanan pelanggan melalui formulir berikut.")

# Sidebar
with st.sidebar:
    st.header("Informasi Kasir")

    nama_kasir = st.text_input("Nama Kasir")

    shift = st.selectbox(
        "Pilih Shift Kerja",
        ["Pagi", "Siang"]
    )

    st.divider()

    if st.button("Reset Seluruh Transaksi"):
        st.session_state.pesanan = []
        st.success("Seluruh transaksi berhasil direset.")

# Informasi kasir
st.subheader("Informasi Operasional")

if nama_kasir:
    st.success(f"Kasir bertugas: {nama_kasir} | Shift: {shift}")
else:
    st.warning("Silakan isi nama kasir pada sidebar.")

# Formulir pemesanan
st.subheader("Formulir Pemesanan")

with st.form("form_pesanan", clear_on_submit=True):

    nama_pemesan = st.text_input("Nama Pemesan")

    menu = st.selectbox(
        "Pilih Menu",
        list(menu_harga.keys()
    ))

    jumlah = st.number_input(
        "Jumlah Porsi",
        min_value=1,
        max_value=100,
        value=1,
        step=1
    )

    bungkus = st.checkbox("Tambahan Bungkus / Take-Away (+Rp2.000 per porsi)")

    submit = st.form_submit_button("Tambah Pesanan")

    if submit:
        if nama_pemesan.strip() == "":
            st.error("Nama pemesan tidak boleh kosong!")

        elif nama_kasir.strip() == "":
            st.error("Nama kasir harus diisi terlebih dahulu!")

        else:
            harga = menu_harga[menu]
            biaya_bungkus = 2000 if bungkus else 0
            total = (harga + biaya_bungkus) * jumlah

            data_pesanan = {
                "Nama Pemesan": nama_pemesan,
                "Menu": menu,
                "Harga": harga,
                "Jumlah": jumlah,
                "Take-Away": "Ya" if bungkus else "Tidak",
                "Total": total
            }

            st.session_state.pesanan.append(data_pesanan)

            st.success("Pesanan berhasil ditambahkan!")

# Rekap pesanan
st.subheader("Rekap Pesanan")

if st.session_state.pesanan:

    st.dataframe(
        st.session_state.pesanan,
        use_container_width=True
    )

    # Menghitung total pendapatan
    total_pendapatan = sum(
        pesanan["Total"] for pesanan in st.session_state.pesanan
    )

    jumlah_transaksi = len(st.session_state.pesanan)

    st.subheader("Total Pendapatan Kantin")

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Jumlah Transaksi",
            jumlah_transaksi
        )

    with col2:
        st.metric(
            "Total Pendapatan",
            f"Rp {total_pendapatan:,.0f}"
        )

    st.success("Data transaksi berhasil ditampilkan.")
else:
    st.warning("Belum ada pesanan yang dimasukkan.")
