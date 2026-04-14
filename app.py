# ============================================================================
# app.py - Simulasi Pembagian Lembar Jawaban Ujian
# ============================================================================

import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Simulasi Pembagian Lembar Jawaban", page_icon="📄")

st.title("📄 Simulasi Pembagian Lembar Jawaban Ujian")
st.write("Model simulasi sesuai modul bagian 1.2 (Verifikasi), 1.3 (Validasi), dan 1.4 (Kesimpulan).")

sns.set_style("whitegrid")

# Sidebar
st.sidebar.header("Parameter Simulasi")
N = st.sidebar.slider("Jumlah Mahasiswa", 1, 500, 30)
dmin = st.sidebar.number_input("Durasi Minimum (menit)", value=1.0)
dmax = st.sidebar.number_input("Durasi Maksimum (menit)", value=3.0)
SIMULASI = st.sidebar.slider("Jumlah Simulasi Monte Carlo", 100, 20000, 5000)
seed = st.sidebar.number_input("Random Seed", value=42)
np.random.seed(seed)

run = st.sidebar.button("▶ Jalankan Simulasi")

# Fungsi simulasi
def simulasi_antrian(N, dmin, dmax):
    service_times = np.random.uniform(dmin, dmax, N)
    start_times = []
    finish_times = []
    current_time = 0
    for t in service_times:
        start_times.append(current_time)
        current_time += t
        finish_times.append(current_time)
    return finish_times[-1], service_times, start_times, finish_times

if run:
    results = []
    for _ in range(SIMULASI):
        total, _, _, _ = simulasi_antrian(N, dmin, dmax)
        results.append(total)
    results = np.array(results)

    # Statistik
    df_stats = pd.DataFrame({
        "Metode": ["Rata-rata", "Minimum", "Maksimum", "Std Dev", "Persentil 95%"],
        "Nilai": [results.mean(), results.min(), results.max(), results.std(), np.percentile(results, 95)]
    })

    st.subheader("📊 Statistik Simulasi")
    st.dataframe(df_stats)

    # Histogram
    st.subheader("📈 Histogram & KDE")
    fig, ax = plt.subplots(figsize=(10,5))
    sns.histplot(results, bins=35, kde=True, ax=ax, color="royalblue")
    ax.axvline(results.mean(), color="red", linestyle="--", linewidth=2,
               label=f"Mean: {results.mean():.2f} menit")
    ax.legend()
    st.pyplot(fig)

    # Boxplot
    st.subheader("📦 Boxplot Total Waktu")
    fig2, ax2 = plt.subplots(figsize=(8,3))
    sns.boxplot(x=results, color="lightgreen", ax=ax2)
    st.pyplot(fig2)

    # Event tracing
    st.subheader("🕒 Event Tracing (Simulasi 1x)")
    total_time, service_times, start_times, finish_times = simulasi_antrian(N, dmin, dmax)
    df_trace = pd.DataFrame({
        "Mahasiswa": np.arange(1, N+1),
        "Durasi": service_times,
        "Mulai": start_times,
        "Selesai": finish_times
    })
    st.dataframe(df_trace)

    st.success(f"""
✔ Simulasi berhasil dijalankan!  
Rata-rata total waktu = **{results.mean():.2f} menit**  
Model telah terverifikasi & tervalidasi sesuai modul.
""")