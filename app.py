import io
import re
import sys
import time
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

sys.setrecursionlimit(20000)

# ==========================================
# 1. ALGORITMA NAIVE STRING MATCHING
# ==========================================

def naive_search_iterative(text: str, pattern: str) -> int:
    n, m = len(text), len(pattern)
    if m == 0 or m > n:
        return 0
    count = 0
    for i in range(n - m + 1):
        match = True
        for j in range(m):
            if text[i + j] != pattern[j]:
                match = False
                break
        if match:
            count += 1
    return count


def naive_search_recursive(text: str, pattern: str, i: int = 0) -> int:
    n, m = len(text), len(pattern)
    if m == 0 or i > n - m:
        return 0
    match = True
    for j in range(m):
        if text[i + j] != pattern[j]:
            match = False
            break
    return (1 if match else 0) + naive_search_recursive(text, pattern, i + 1)


# ==========================================
# 2. FUNGSI BENCHMARK & HELPER
# ==========================================

@st.cache_data
def load_dataset(filepath: str = "tourism_with_id.csv") -> pd.DataFrame:
    df = pd.read_csv(filepath)
    df["Description"] = df["Description"].fillna("").astype(str)
    return df


def run_benchmark(
    descriptions: list[str],
    keyword: str,
    sizes: list[int],
    repeats: int = 5,
    mode: str = "Keduanya (Perbandingan)",
):
    results = []
    pattern = keyword.lower()
    run_iter = mode in ("Iteratif", "Keduanya (Perbandingan)")
    run_rec = mode in ("Rekursif", "Keduanya (Perbandingan)")

    for n in sizes:
        subset = [desc.lower() for desc in descriptions[:n]]
        row = {
            "Jumlah Destinasi (n)": n,
            "Total Karakter": sum(len(t) for t in subset),
        }

        matches = 0
        if run_iter:
            start = time.perf_counter()
            for _ in range(repeats):
                matches = sum(naive_search_iterative(text, pattern) for text in subset)
            iter_time_ms = ((time.perf_counter() - start) / repeats) * 1000
            row["Iteratif (ms)"] = round(iter_time_ms, 4)

        if run_rec:
            start = time.perf_counter()
            for _ in range(repeats):
                rec_matches = sum(naive_search_recursive(text, pattern) for text in subset)
            rec_time_ms = ((time.perf_counter() - start) / repeats) * 1000
            row["Rekursif (ms)"] = round(rec_time_ms, 4)
            if not run_iter:
                matches = rec_matches

        row["Kemunculan Kata"] = matches
        results.append(row)

    return pd.DataFrame(results)


def highlight_keyword(text: str, keyword: str) -> str:
    if not keyword:
        return text
    pattern = re.compile(re.escape(keyword), re.IGNORECASE)
    return pattern.sub(lambda m: f"**:orange[{m.group(0)}]**", text)


# ==========================================
# 3. KONFIGURASI & GAYA TAMPILAN
# ==========================================

st.set_page_config(
    page_title="Naive String Matching — Wisata Indonesia",
    page_icon="🗺️",
    layout="wide",
)

st.markdown(
    """
    <style>
    .hero-box {
        padding: 1.4rem 1.8rem;
        border-radius: 14px;
        background: linear-gradient(135deg, #0f2027 0%, #203a43 55%, #2c5364 100%);
        border: 1px solid rgba(255, 255, 255, 0.12);
        margin-bottom: 1.2rem;
    }
    .hero-badge {
        display: inline-block;
        padding: 0.25rem 0.7rem;
        border-radius: 999px;
        background: rgba(56, 189, 248, 0.18);
        color: #7dd3fc;
        font-size: 0.8rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    .hero-title {
        font-size: 1.9rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
    }
    .hero-sub {
        color: #cbd5e1;
        font-size: 0.95rem;
        margin-top: 0.35rem;
        margin-bottom: 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Muat dataset
try:
    df = load_dataset("tourism_with_id.csv")
except FileNotFoundError:
    st.error("File `tourism_with_id.csv` tidak ditemukan di folder yang sama dengan `app.py`.")
    st.stop()

max_data = len(df)

# ==========================================
# 4. SIDEBAR (PANEL KONTROL)
# ==========================================

PRESET_MAP = {
    "pantai (Normal)": "pantai",
    "sejarah (Normal)": "sejarah",
    "alam (Normal)": "alam",
    "zzzzz (Best Case — jarang cocok)": "zzzzz",
    "yang (Mendekati Worst Case — banyak awalan cocok)": "yang",
    "Custom...": None,
}

with st.sidebar:
    st.header("Pengaturan Uji")

    mode = st.radio(
        "Pilih Metode Algoritma:",
        options=["Keduanya (Perbandingan)", "Iteratif", "Rekursif"],
        index=0,
    )

    preset_label = st.selectbox(
        "Pilih Kata Kunci / Skenario:",
        options=list(PRESET_MAP.keys()),
    )
    if PRESET_MAP[preset_label] is None:
        keyword = st.text_input("Masukkan Kata Kunci (m):", value="candi")
    else:
        keyword = PRESET_MAP[preset_label]

    sizes_input = st.text_input(
        f"Variasi Ukuran Data n (1–{max_data}):",
        value=f"1, 10, 50, 100, 200, 300, {max_data}",
        help="Pisahkan dengan koma, contoh: 1, 10, 50, 100, 200, 300, 437",
    )
    repeats = st.slider("Pengulangan (Averaging):", min_value=1, max_value=15, value=5)

    run_btn = st.button("Jalankan Analisis", type="primary", use_container_width=True)

    st.divider()
    st.caption("**Tugas Besar AKA — S1IF-13-07**")
    st.caption(
        "• Hafidz Samai Syamsi (109082500183)\n"
        "• Rafif Arfa Dhiapraja (109082500041)\n"
        "• Naufal Bintang Pratama (109082500096)"
    )

# ==========================================
# 5. HALAMAN UTAMA
# ==========================================

st.markdown(
    f"""
    <div class="hero-box">
        <div class="hero-badge">Kompleksitas: Best Ω(n) | Worst O(n · m) &nbsp;|&nbsp; Dataset: {max_data} Destinasi Wisata</div>
        <h1 class="hero-title">Naive String Matching: Iteratif vs Rekursif</h1>
        <p class="hero-sub">Analisis performa pencarian kata kunci pada deskripsi destinasi wisata Indonesia (Indonesia Tourism Destination Dataset).</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if not run_btn:
    st.info("Pilih metode algoritma, kata kunci, dan ukuran data di panel sebelah kiri, lalu klik **Jalankan Analisis**.")
    st.stop()

if not keyword.strip():
    st.warning("Kata kunci tidak boleh kosong.")
    st.stop()

try:
    sizes = sorted({int(x.strip()) for x in sizes_input.split(",") if x.strip()})
    sizes = [s for s in sizes if 1 <= s <= max_data]
    if not sizes:
        raise ValueError
except ValueError:
    st.error(f"Format ukuran data n tidak valid. Masukkan angka 1 sampai {max_data} dipisahkan koma.")
    st.stop()

with st.spinner(f"Menjalankan benchmark ({mode})..."):
    res_df = run_benchmark(df["Description"].tolist(), keyword.strip(), sizes, repeats, mode)

# KPI Cards (ambil baris n terbesar)
last = res_df.iloc[-1]

if mode == "Keduanya (Perbandingan)":
    iter_max = last["Iteratif (ms)"]
    rec_max = last["Rekursif (ms)"]
    speedup = rec_max / iter_max if iter_max > 0 else 0

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Ukuran Data Terbesar (n)", f"{int(last['Jumlah Destinasi (n)'])} destinasi")
    c2.metric(f"Kemunculan '{keyword}'", f"{int(last['Kemunculan Kata'])} kali")
    c3.metric("Iteratif (n terbesar)", f"{iter_max:.2f} ms")
    c4.metric("Rekursif (n terbesar)", f"{rec_max:.2f} ms", delta=f"{speedup:.2f}x lebih lambat", delta_color="inverse")
elif mode == "Iteratif":
    c1, c2, c3 = st.columns(3)
    c1.metric("Ukuran Data Terbesar (n)", f"{int(last['Jumlah Destinasi (n)'])} destinasi")
    c2.metric(f"Kemunculan '{keyword}'", f"{int(last['Kemunculan Kata'])} kali")
    c3.metric("Waktu Iteratif (n terbesar)", f"{last['Iteratif (ms)']:.2f} ms")
else:
    c1, c2, c3 = st.columns(3)
    c1.metric("Ukuran Data Terbesar (n)", f"{int(last['Jumlah Destinasi (n)'])} destinasi")
    c2.metric(f"Kemunculan '{keyword}'", f"{int(last['Kemunculan Kata'])} kali")
    c3.metric("Waktu Rekursif (n terbesar)", f"{last['Rekursif (ms)']:.2f} ms")

st.write("")

# Tabs untuk hasil
tab_grafik, tab_tabel, tab_wisata = st.tabs(["Grafik Performa", "Tabel Benchmark", "Hasil Pencarian Wisata"])

with tab_grafik:
    fig, ax = plt.subplots(figsize=(9.5, 4.6))
    fig.patch.set_facecolor("white")
    ax.set_facecolor("#f8fafc")

    if "Iteratif (ms)" in res_df.columns:
        ax.plot(
            res_df["Jumlah Destinasi (n)"], res_df["Iteratif (ms)"],
            marker="o", linewidth=2.5, markersize=7, color="#0284c7", label="Iteratif"
        )
    if "Rekursif (ms)" in res_df.columns:
        ax.plot(
            res_df["Jumlah Destinasi (n)"], res_df["Rekursif (ms)"],
            marker="s", linewidth=2.5, markersize=7, color="#e11d48", label="Rekursif"
        )

    ax.set_title(
        f"Running Time Naive String Matching — {mode} (Kata Kunci: '{keyword}')",
        fontsize=12, fontweight="bold", pad=12, color="#0f172a"
    )
    ax.set_xlabel("Jumlah Destinasi Wisata (n)", fontsize=10, color="#334155")
    ax.set_ylabel("Waktu Eksekusi Rata-rata (ms)", fontsize=10, color="#334155")
    ax.grid(True, linestyle="--", alpha=0.5, color="#cbd5e1")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=True, facecolor="white", edgecolor="#e2e8f0")
    plt.tight_layout()

    st.pyplot(fig)

    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=300)
    st.download_button(
        label="Unduh Grafik PNG (Resolusi Tinggi untuk Poster)",
        data=buf.getvalue(),
        file_name=f"grafik_naive_string_{keyword}.png",
        mime="image/png",
    )

with tab_tabel:
    st.dataframe(res_df, use_container_width=True, hide_index=True)

with tab_wisata:
    matched_rows = df[df["Description"].str.contains(re.escape(keyword), case=False, na=False)]
    st.write(f"Ditemukan **{len(matched_rows)}** destinasi wisata yang memuat kata kunci **'{keyword}'**.")

    for _, row in matched_rows.head(6).iterrows():
        with st.expander(f"{row.get('Place_Name', 'Destinasi')} — {row.get('City', '')} ({row.get('Category', '')})"):
            st.markdown(highlight_keyword(row["Description"], keyword))
