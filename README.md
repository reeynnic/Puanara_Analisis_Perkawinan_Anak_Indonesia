# 🎀 Puanara — Analisis Perkawinan Anak di Indonesia

**Project UAS Analisis Data Multivariat (ADM)**

Puanara adalah website informasi interaktif yang menyajikan hasil penelitian mengenai hubungan faktor sosial, ekonomi, pendidikan, dan pemberdayaan perempuan dengan persentase perkawinan anak pada 38 provinsi di Indonesia.

Penelitian ini membandingkan tiga metode regresi, yaitu **Ordinary Least Squares (OLS)**, **Stepwise Regression**, dan **Ridge Regression**, dengan evaluasi **Leave-One-Out Cross-Validation (LOOCV)**. Website dikembangkan agar hasil analisis statistik dapat dijelajahi dan dipahami secara lebih mudah.

## Tujuan penelitian

- Mengidentifikasi indikator yang memiliki hubungan statistik dengan persentase perkawinan anak.
- Membandingkan performa OLS, Stepwise, dan Ridge Regression.
- Menyajikan data dan hasil analisis melalui visualisasi yang interaktif dan mudah dipahami.

## Dataset

Dataset disusun dari publikasi Badan Pusat Statistik (BPS) dan mencakup **38 provinsi**, dengan indikator tahun 2025, kecuali IDG tahun 2024.

| Variabel | Keterangan |
| --- | --- |
| Y | Persentase perkawinan anak |
| X1 | Rata-rata lama sekolah perempuan |
| X2 | Persentase penduduk miskin |
| X3 | Akses internet perempuan |
| X4 | Kepadatan penduduk (menggunakan transformasi log pada model) |
| X5 | Angka partisipasi sekolah usia 16–18 tahun |
| X6 | Tingkat partisipasi angkatan kerja perempuan |
| X7 | Gini Ratio |
| X8 | Indeks Pemberdayaan Gender (2024) |

File dataset dan notebook penelitian tersedia di folder [`research/`](research/).

## Metodologi

1. Pengumpulan data dan pemeriksaan kelengkapan dataset.
2. Exploratory Data Analysis (EDA): statistik deskriptif, histogram, boxplot, korelasi Pearson, dan VIF.
3. Pemodelan regresi OLS, Stepwise (seleksi variabel berdasarkan AIC), dan Ridge (regularisasi).
4. Diagnostik model dan analisis sensitivitas.
5. Evaluasi menggunakan LOOCV: 37 provinsi sebagai data latih dan satu provinsi sebagai data uji pada setiap iterasi, diulang sebanyak 38 kali.
6. Penyajian hasil penelitian melalui Puanara.

## Hasil evaluasi

| Metode | RMSE | MAE | R² prediktif |
| --- | ---: | ---: | ---: |
| OLS | 3,267 | 2,455 | −0,041 |
| Stepwise | 3,160 | 2,384 | 0,026 |
| Ridge | **3,086** | **2,298** | **0,071** |

RMSE dan MAE dinyatakan dalam poin persentase. Ridge memberikan hasil evaluasi terbaik di antara tiga metode yang diuji, meskipun kemampuan prediktifnya masih terbatas. Hasil penelitian menunjukkan asosiasi statistik, bukan bukti hubungan sebab-akibat.

## Fitur aplikasi

| Menu | Fungsi |
| --- | --- |
| Beranda | Ringkasan penelitian dan indikator utama |
| Wilayah | Peta Indonesia interaktif serta perbandingan data antarprovinsi |
| Eksplorasi data | Pencarian dan pengurutan data, ekspor CSV, statistik deskriptif, histogram, dan boxplot |
| Analisis | Korelasi, VIF, hasil regresi, serta diagnostik model |
| Evaluasi model | Perbandingan RMSE, MAE, R² prediktif, dan grafik aktual versus prediksi LOOCV |
| Tentang riset | Tujuan, metodologi, sumber data, dan batasan penelitian |

Tampilan juga menyediakan maskot Pita, pilihan tema terang/gelap, dan pengaturan animasi.

## Alur integrasi

```mermaid
flowchart LR
    A["Dataset Excel + Notebook"] --> B["build_data.py"]
    B --> C["Data, tabel, dan grafik tersimpan"]
    C --> D["UI HTML, CSS, JavaScript"]
    D --> E["Streamlit app.py"]
```

Notebook di folder `research/` merupakan sumber analisis. File `build_data.py` menyalin dataset dan output notebook yang telah tersimpan menjadi `web/data.js` serta gambar grafik.

Aplikasi `app.py` merangkai antarmuka HTML, CSS, dan JavaScript lalu menampilkannya melalui Streamlit. Aplikasi tidak menjalankan ulang pelatihan model, tidak menerima input angka untuk prediksi baru, dan tidak mengubah dataset penelitian.

## Teknologi

- Python dan Jupyter Notebook / Google Colab
- Pandas, NumPy, SciPy, Statsmodels, dan Matplotlib (analisis)
- Streamlit (menjalankan aplikasi)
- HTML, CSS, dan JavaScript (antarmuka interaktif berbantuan AI)

## Struktur repository

```text
Puanara_Analisis_Perkawinan_Anak_Indonesia/
├── research/
│   ├── Dataset_Gabungan_38_Provinsi_2025.xlsx
│   └── Source Code Project UAS ADM.ipynb
├── web/
│   ├── assets/
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   ├── data.js
│   ├── map.js
│   └── map-data.js
├── app.py
├── build_data.py
├── requirements.txt
└── README.md
```

## Cara menjalankan aplikasi

Pastikan Python sudah terpasang.

**1. Clone repository**

```bash
git clone https://github.com/reeynnic/Puanara_Analisis_Perkawinan_Anak_Indonesia.git
cd Puanara_Analisis_Perkawinan_Anak_Indonesia
```

**2. Buat virtual environment (opsional)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**3. Instal dependensi aplikasi**

```bash
python -m pip install -r requirements.txt
```

**4. Jalankan Streamlit**

```bash
streamlit run app.py
```

Buka [http://localhost:8501](http://localhost:8501) pada browser jika halaman tidak terbuka otomatis.

### Memperbarui output penelitian (opsional)

Jika notebook atau dataset diperbarui, jalankan notebook asli dan simpan seluruh output yang dibutuhkan. Kemudian, dari root repository, jalankan:

```bash
python -m pip install pandas openpyxl lxml
python build_data.py
```

Skrip ini memakai posisi cell notebook yang telah ditentukan; jika struktur cell berubah, pemetaan output perlu disesuaikan. Langkah ini tidak diperlukan untuk menjalankan versi aplikasi yang sudah tersedia.

## Deployment

Project dapat di-deploy menggunakan Streamlit Community Cloud. Gunakan repository ini, branch `main`, dan `app.py` sebagai main file. Pastikan seluruh komponen aplikasi telah diunggah sebelum deployment.

## Kontribusi tim

- **Data analysis & regression modeling:** pengumpulan dataset, preprocessing, EDA, pemodelan regresi, dan evaluasi LOOCV.
- **Application integration & deployment:** integrasi hasil notebook, pengujian aplikasi, konfigurasi Streamlit, dan dokumentasi.

Antarmuka dikembangkan dengan bantuan AI sebagai media penyajian hasil penelitian.

## Sumber dan kredit

- Dataset: publikasi Badan Pusat Statistik (BPS), dihimpun oleh kelompok penelitian.
- Sumber analisis: notebook dan dataset pada folder `research/`.
- Batas provinsi: data BIG/RBI 2023 yang dihimpun oleh [Miky Setiawan](https://github.com/mikysetiawan/indonesia-geojson-maps-38-province-514-cities) (CC BY 4.0). Detail kredit dan penyesuaian tersedia di [MAP-CREDITS.txt](web/assets/MAP-CREDITS.txt). Peta digunakan untuk visualisasi, bukan sebagai peta batas wilayah resmi.

---

**Puanara • Project UAS Analisis Data Multivariat**
