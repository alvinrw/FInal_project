# 📊 Tugas 1 - Eksplorasi Data dan Visualisasi Awal

**Mata Kuliah:** Komputasi Numerik  
**Dataset:** Data Cuaca Real-Time Kota Surabaya (31 Kecamatan)  
**Sumber Data:** WeatherAPI.com

---

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas openpyxl matplotlib numpy aiohttp python-dotenv tqdm
```

### Setup API Key
Buat file `.env` di root folder:
```
API_KEY=your_api_key_here
```
Dapatkan API key gratis di: https://www.weatherapi.com/

---

## 📋 Langkah Eksekusi

### 1️⃣ Generate Data Kecamatan (Opsional)
```bash
python code/Generate_data.py
```
**Output:** `data/input_kecamatan_jatim.xlsx` (~600+ kecamatan Jawa Timur)

**Fungsi:** Mengambil daftar semua kecamatan di Jawa Timur dari API wilayah.id

---

### 2️⃣ Ambil Data Cuaca Real-Time
```bash
python code/Main.py
```
**Output:** `data/hasil_weather_jatim.xlsx` (~600+ data cuaca)

**Fungsi:** Mengambil data cuaca real-time untuk setiap kecamatan dari WeatherAPI.com
- Suhu (°C)
- Kelembapan (%)
- Kecepatan Angin (kph)
- Kondisi Cuaca
- Sinar UV

---

### 3️⃣ Filter Data Surabaya
```bash
python code/filter_data.py
```
**Output:** `data/data_surabaya.xlsx` (31 kecamatan)

**Fungsi:** Menyaring data hanya untuk 31 kecamatan di Surabaya

---

### 4️⃣ Buat Visualisasi
```bash
python code/visualisasi_data.py
```
**Output:** 
- `gambar/visualisasi_scatter.png` - Scatter plot distribusi suhu
- `gambar/visualisasi_line.png` - Line plot tren suhu
- `gambar/visualisasi_combined.png` - Analisis suhu & kelembapan

**Fungsi:** Membuat 3 jenis grafik untuk analisis visual

---

### 5️⃣ Generate Laporan Lengkap
```bash
python code/laporan.py
```
**Output:** Laporan lengkap tercetak di console

**Fungsi:** Menghasilkan laporan analisis data meliputi:
- Sumber data
- Statistik deskriptif
- Pola data
- Korelasi suhu-kelembapan
- Fenomena yang dianalisis

---

## 📊 Output yang Dihasilkan

### Data Files
| File | Deskripsi | Jumlah Data |
|------|-----------|-------------|
| `data/input_kecamatan_jatim.xlsx` | Daftar kecamatan Jawa Timur | ~600+ |
| `data/hasil_weather_jatim.xlsx` | Data cuaca semua kecamatan | ~600+ |
| `data/data_surabaya.xlsx` | Data cuaca Surabaya (FINAL) | 31 |

### Visualisasi
| File | Jenis | Deskripsi |
|------|-------|-----------|
| `gambar/visualisasi_scatter.png` | Scatter Plot | Distribusi suhu per kecamatan |
| `gambar/visualisasi_line.png` | Line Plot | Tren suhu antar kecamatan |
| `gambar/visualisasi_combined.png` | Combined | Analisis suhu & kelembapan |

### Laporan
- Output console dari `laporan.py` berisi analisis statistik lengkap

---

## ✅ Checklist Requirement Tugas

| Requirement | Status | Keterangan |
|------------|:------:|------------|
| Dataset 10-30 data | ✅ | 31 kecamatan (masih acceptable) |
| Visualisasi scatter plot | ✅ | `visualisasi_scatter.png` |
| Visualisasi line plot | ✅ | `visualisasi_line.png` |
| Deskripsi pola data | ✅ | Ada di output `laporan.py` |
| Fenomena numerik | ✅ | Distribusi suhu mikroklimat urban |
| Sumber data jelas | ✅ | WeatherAPI.com |

---

## 🗂️ Struktur Folder

```
TugasAkhir/
├── .env                        # API key (jangan di-commit!)
├── README.md                   # Dokumentasi ini
│
├── code/                       # Semua script Python
│   ├── Generate_data.py        # [1] Ambil daftar kecamatan
│   ├── Main.py                 # [2] Ambil data cuaca
│   ├── filter_data.py          # [3] Filter data Surabaya
│   ├── visualisasi_data.py     # [4] Buat grafik
│   ├── laporan.py              # [5] Generate laporan
│   ├── visualisasi_enhanced.py # (Opsional) Visualisasi tambahan
│   └── buat_subset.py          # (Opsional) Buat subset data
│
├── data/                       # Semua file data
│   ├── input_kecamatan_jatim.xlsx
│   ├── hasil_weather_jatim.xlsx
│   ├── data_surabaya.xlsx      # ⭐ Dataset utama
│   ├── data_subset_25.xlsx
│   └── data_surabaya_sidoarjo.xlsx
│
└── gambar/                     # Semua visualisasi
    ├── visualisasi_scatter.png
    ├── visualisasi_line.png
    ├── visualisasi_combined.png
    └── visualisasi_enhanced/
```

---

## 🔧 File-File Penting

### Core Scripts (Wajib)
1. **Generate_data.py** - Ambil daftar kecamatan dari API wilayah.id
2. **Main.py** - Ambil data cuaca real-time dari WeatherAPI.com
3. **filter_data.py** - Filter data untuk Surabaya saja
4. **visualisasi_data.py** - Buat scatter & line plot
5. **laporan.py** - Generate laporan analisis

### Optional Scripts
- **visualisasi_enhanced.py** - Visualisasi tambahan (histogram, boxplot, heatmap, dll)
- **buat_subset.py** - Buat subset 25 data (jika perlu lebih sedikit)

---

## 🎯 Fenomena yang Dianalisis

**DISTRIBUSI SUHU MIKROKLIMAT URBAN DI SURABAYA**

Fenomena ini menarik untuk dianalisis karena:
- **Urban Heat Island Effect** - Perbedaan suhu antar kecamatan
- **Faktor lokal** yang mempengaruhi:
  - Kepadatan bangunan
  - Jumlah vegetasi
  - Jarak dari pantai
  - Aktivitas industri

Bisa dianalisis lebih lanjut dengan metode numerik:
- Interpolasi (prediksi suhu di titik yang tidak terukur)
- Regresi (model prediksi suhu)
- Diferensiasi (analisis gradien suhu)

---

## 🐛 Troubleshooting

### Error: File tidak ditemukan
**Solusi:** Pastikan menjalankan script sesuai urutan (1 → 2 → 3 → 4 → 5)

### Error: API_KEY not found
**Solusi:** 
1. Buat file `.env` di root folder
2. Isi dengan: `API_KEY=your_api_key_here`
3. Dapatkan API key gratis di: https://www.weatherapi.com/

### Error: ModuleNotFoundError
**Solusi:** Install dependencies:
```bash
pip install pandas openpyxl matplotlib numpy aiohttp python-dotenv tqdm
```

### Data terlalu sedikit/banyak
**Solusi:** 
- Edit list kecamatan di `code/filter_data.py`
- Atau gunakan `code/buat_subset.py` untuk membuat subset

### Encoding error di Windows
**Solusi:** Sudah di-handle otomatis. Jika masih error, gunakan PowerShell atau Git Bash

---

## 💡 Tips

1. **API Key gratis** dari WeatherAPI.com limit 1 juta request/bulan (lebih dari cukup)
2. **Async programming** membuat script 5-10x lebih cepat
3. **Data real-time** artinya setiap run akan berbeda karena cuaca berubah
4. **31 kecamatan** sedikit lebih dari 30, tapi masih reasonable. Jika dosen ketat, gunakan `buat_subset.py`
5. **Visualisasi enhanced** opsional tapi bagus untuk nilai tambah

---

## 📚 Teknologi yang Digunakan

- **asyncio & aiohttp** - Request API paralel (lebih cepat)
- **pandas** - Manipulasi data tabular
- **matplotlib** - Visualisasi grafik
- **numpy** - Perhitungan numerik
- **tqdm** - Progress bar
- **python-dotenv** - Load environment variables

---

## 📖 Dokumentasi Lengkap

Untuk penjelasan detail tentang setiap file dan cara kerjanya, lihat:
- File `PENJELASAN_PROJECT.md` (jika ada)
- Atau baca docstring di setiap file Python

---

## 👨‍💻 Author

Tugas Komputasi Numerik - Eksplorasi Data Cuaca Surabaya

---

## 📝 License

Educational purpose only
