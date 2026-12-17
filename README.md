# Analisis Kompleksitas Algoritma: Naive String Matching (Iteratif vs Rekursif)

Tugas Besar mata kuliah **Analisis Kompleksitas Algoritma (AKA)** — Kelas **S1IF-13-07**.

Aplikasi web interaktif berbasis **Streamlit** untuk membandingkan performa waktu eksekusi algoritma **Naive String Matching** versi **Iteratif** dan **Rekursif** pada studi kasus pencarian kata kunci di deskripsi destinasi wisata Indonesia.

🔗 **Live Demo Aplikasi:** [Buka Aplikasi Streamlit](https://tubes-aka-naive-string-t9nmjwgceh6sbpgtfpusje.streamlit.app)

---

## 👥 Anggota Kelompok
* **Hafidz Samai Syamsi** — `109082500183`
* **Rafif Arfa Diapraja** — `109082500041`
* **Naufal Bintang Pratama** — `109082500096`

---

## 📖 Deskripsi Studi Kasus & Algoritma
* **Studi Kasus:** Mencari kemunculan kata kunci tertentu (seperti `pantai`, `sejarah`, `alam`, `kuliner`, dll.) pada kolom deskripsi (`Description`) dari 437 destinasi wisata di Indonesia.
* **Dataset:** [Indonesia Tourism Destination Dataset (Kaggle)](https://www.kaggle.com/datasets/aprabowo/indonesia-tourism-destination) (`tourism_with_id.csv`).
* **Algoritma:** Naive String Matching dengan dua pendekatan:
  1. **Iteratif:** Menggunakan perulangan bersarang (*nested loop*).
  2. **Rekursif:** Menggunakan pemanggilan fungsi berulang untuk menggeser indeks pencarian pada teks.
* **Kompleksitas Waktu Teoretis:** $O(n \cdot m)$, di mana $n$ adalah ukuran teks/jumlah destinasi yang dipindai dan $m$ adalah panjang kata kunci (*pattern*).

---

## ✨ Fitur Aplikasi
* **Pengaturan Uji Fleksibel:** Pilihan kata kunci cepat (*preset*) maupun *custom*, variasi ukuran input $n$, serta jumlah pengulangan (*averaging*) agar hasil benchmark lebih stabil.
* **Kartu Ringkasan (*Metric Cards*):** Menampilkan total kemunculan kata kunci dan perbandingan kecepatan Iteratif vs Rekursif pada ukuran data terbesar.
* **Visualisasi Grafik & Tabel:** Grafik perbandingan waktu eksekusi (dilengkapi tombol unduh PNG resolusi tinggi) dan tabel data benchmark.
* **Pratinjau Hasil Pencarian:** Menampilkan destinasi wisata yang cocok lengkap dengan *highlight* kata kunci pada deskripsinya.

---

## 📁 Struktur Repositori
```text
├── app.py                 # Kode utama aplikasi Streamlit & algoritma Naive String Matching
├── requirements.txt       # Daftar library Python yang dibutuhkan
├── tourism_with_id.csv    # Dataset destinasi wisata Indonesia
└── README.md              # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan Secara Lokal

1. **Clone repositori ini:**
   ```bash
   git clone <url-repositori-github-kamu>
   cd <nama-folder-repositori>
   ```

2. **Install library yang dibutuhkan:**
   ```bash
   pip install -r requirements.txt
   ```
   *(Atau gunakan `py -m pip install -r requirements.txt` di Windows jika `pip` belum terdaftar di PATH).*

3. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```
   *(Atau gunakan `py -m streamlit run app.py`).*