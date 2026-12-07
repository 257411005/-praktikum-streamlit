# banding_wilayah.py - Praktikum 9: Perbandingan Omzet Antarwilayah
# Versi untuk deploy (modul10): jalur data dan pembacaan CSV disesuaikan.
from pathlib import Path

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Praktikum 9 - Banding Wilayah", layout="wide")


def rupiah(angka):
    """Format angka menjadi 'Rp 1.234.000' (tanda minus di depan bila negatif)."""
    teks = "Rp " + f"{abs(angka):,.0f}".replace(",", ".")
    return "-" + teks if angka < 0 else teks


def cari_berkas():
    # Alamat dihitung dari lokasi berkas ini, bukan dari folder kerja.
    # Berkas ini ada di modul10/, data bersama ada di data/ pada akar repositori.
    folder = Path(__file__).resolve().parent
    kandidat = (
        folder / "data" / "penjualan.csv",
        folder.parent / "data" / "penjualan.csv",
        folder / "penjualan.csv",
    )
    for p in kandidat:
        if p.exists():
            return str(p)
    st.error("Berkas penjualan.csv tidak ditemukan (letakkan di folder data/).")
    st.stop()


@st.cache_data
def muat_data(path):
    # Pemisah (koma atau titik koma) dikenali otomatis dari baris pertama;
    # utf-8-sig membuang BOM UTF-8 bila ada.
    df = pd.read_csv(
        path, sep=None, engine="python", encoding="utf-8-sig", parse_dates=["tanggal"]
    )
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data(cari_berkas())
wilayah = sorted(df["wilayah"].unique())

st.title("Perbandingan Omzet Antarwilayah")

# Wilayah B tidak menawarkan wilayah yang sudah dipilih sebagai A.
kol_a, kol_b = st.columns(2)
a = kol_a.selectbox("Wilayah A", wilayah, index=0)
b = kol_b.selectbox("Wilayah B", [w for w in wilayah if w != a], index=0)

# KPI: omzet masing-masing wilayah dan selisihnya (A - B)
omzet = df.groupby("wilayah")["total"].sum()
omzet_a, omzet_b = omzet[a], omzet[b]
selisih = omzet_a - omzet_b
persen = f"{selisih / omzet_b:+.1%} dibanding {b}" if omzet_b else None

m1, m2, m3 = st.columns(3)
m1.metric(f"Omzet {a}", rupiah(omzet_a))
m2.metric(f"Omzet {b}", rupiah(omzet_b))
m3.metric(f"Selisih ({a} - {b})", rupiah(selisih), delta=persen)

# Omzet bulanan: satu kolom per wilayah -> satu garis per wilayah.
# Bulan tanpa transaksi diisi 0 agar kedua garis memuat semua bulan.
semua_bulan = pd.period_range(df["tanggal"].min(), df["tanggal"].max(), freq="M")
sub = df[df["wilayah"].isin([a, b])]
bulanan = (
    sub.assign(bulan=sub["tanggal"].dt.to_period("M"))
    .groupby(["bulan", "wilayah"])["total"]
    .sum()
    .unstack("wilayah")
    .reindex(index=semua_bulan, columns=[a, b])
    .fillna(0)
)
bulanan.index = bulanan.index.strftime("%Y-%m")

st.subheader("Omzet bulanan (Rp)")
st.line_chart(bulanan)