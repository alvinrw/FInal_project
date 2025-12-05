"""
Laporan Lengkap - Tugas 1: Eksplorasi Data dan Visualisasi Awal
Mata Kuliah: Komputasi Numerik
Dataset: Data Cuaca Wilayah Surabaya dan Sidoarjo
"""

import pandas as pd
import os
import sys

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def generate_report():
    """
    Generate laporan lengkap untuk tugas
    """
    INPUT_FILE = "../data/data_surabaya.xlsx"
    
    if not os.path.exists(INPUT_FILE):
        print("ERROR: Jalankan filter_data.py terlebih dahulu!")
        return
    
    df = pd.read_excel(INPUT_FILE)
    
    print("=" * 70)
    print("LAPORAN TUGAS 1 - EKSPLORASI DATA DAN VISUALISASI AWAL")
    print("=" * 70)
    
    print("\n" + "─" * 70)
    print("1. SUMBER DATA")
    print("─" * 70)
    print("""
Dataset: Data Cuaca Real-Time Wilayah Jawa Timur
Sumber: WeatherAPI.com (API cuaca real-time)
Wilayah: Kecamatan di Surabaya dan Sidoarjo
Metode Pengambilan: Asynchronous API calls menggunakan Python (aiohttp)
Waktu Pengambilan: Real-time (saat script dijalankan)
Jumlah Data: {} kecamatan
    """.format(len(df)))
    
    print("\n" + "─" * 70)
    print("2. DESKRIPSI DATASET")
    print("─" * 70)
    print("\nVariabel yang diukur:")
    print("  - Suhu (°C) - Suhu udara saat ini")
    print("  - Kelembapan (%) - Kelembapan relatif udara")
    print("  - Kecepatan Angin (kph) - Kecepatan angin dalam km/jam")
    print("  - Kondisi Cuaca - Deskripsi kondisi cuaca")
    print("  - Sinar UV - Indeks sinar ultraviolet")
    
    print("\nDaftar Kecamatan:")
    for idx, row in df.iterrows():
        print(f"  {idx+1:2d}. {row['Kecamatan']:30s} - Suhu: {row['Suhu_C']:5.2f}°C, Kelembapan: {row['Kelembapan']:5.1f}%")
    
    print("\n" + "─" * 70)
    print("3. POLA DATA")
    print("─" * 70)
    
    mean_temp = df['Suhu_C'].mean()
    std_temp = df['Suhu_C'].std()
    temp_range = df['Suhu_C'].max() - df['Suhu_C'].min()
    
    print(f"\nAnalisis Suhu:")
    print(f"  - Rata-rata: {mean_temp:.2f}°C")
    print(f"  - Standar Deviasi: {std_temp:.2f}°C")
    print(f"  - Range: {temp_range:.2f}°C (dari {df['Suhu_C'].min():.2f}°C hingga {df['Suhu_C'].max():.2f}°C)")
    
    if temp_range < 2:
        pola = "STABIL"
        deskripsi = "Data suhu menunjukkan pola yang sangat stabil dengan variasi minimal antar wilayah. Ini mengindikasikan kondisi cuaca yang homogen di seluruh area Surabaya dan Sidoarjo."
    elif temp_range < 5:
        pola = "FLUKTUATIF RENDAH"
        deskripsi = "Data suhu menunjukkan fluktuasi rendah dengan variasi kecil antar wilayah. Perbedaan suhu kemungkinan disebabkan oleh faktor lokal seperti kepadatan bangunan, vegetasi, atau jarak dari pantai."
    else:
        pola = "FLUKTUATIF"
        deskripsi = "Data suhu menunjukkan fluktuasi yang signifikan antar wilayah. Variasi ini dapat disebabkan oleh perbedaan geografis, urbanisasi, atau kondisi mikroklimat lokal."
    
    print(f"\n  Pola: {pola}")
    print(f"  Deskripsi: {deskripsi}")
    
    # Humidity analysis
    mean_humidity = df['Kelembapan'].mean()
    print(f"\nAnalisis Kelembapan:")
    print(f"  - Rata-rata: {mean_humidity:.2f}%")
    print(f"  - Range: {df['Kelembapan'].min():.1f}% - {df['Kelembapan'].max():.1f}%")
    
    # Correlation
    correlation = df['Suhu_C'].corr(df['Kelembapan'])
    print(f"\nKorelasi Suhu-Kelembapan: {correlation:.3f}")
    if correlation < -0.3:
        print("  - Terdapat korelasi negatif: semakin tinggi suhu, kelembapan cenderung menurun")
    elif correlation > 0.3:
        print("  - Terdapat korelasi positif: semakin tinggi suhu, kelembapan cenderung meningkat")
    else:
        print("  - Tidak ada korelasi linear yang kuat antara suhu dan kelembapan")
    
    print("\n" + "─" * 70)
    print("4. FENOMENA YANG AKAN DIANALISIS")
    print("─" * 70)
    print("""
Fenomena: DISTRIBUSI SUHU MIKROKLIMAT URBAN DI WILAYAH SURABAYA-SIDOARJO
- Optimasi pertanian urban
    """)
    
    print("\n" + "─" * 70)
    print("5. VISUALISASI YANG DIHASILKAN")
    print("─" * 70)
    print("""
1. visualisasi_scatter.png
   - Scatter plot distribusi suhu
   - Menampilkan variasi suhu antar kecamatan
   - Dilengkapi dengan colormap dan anotasi min/max

2. visualisasi_line.png
   - Line plot tren suhu
   - Menampilkan pola perubahan suhu
   - Dilengkapi dengan area fill dan standar deviasi

3. visualisasi_combined.png
   - Kombinasi analisis suhu dan kelembapan
   - Dua subplot untuk perbandingan
   - Menampilkan korelasi antar variabel
    """)
    
    print("\n" + "=" * 70)
    print("KESIMPULAN")
    print("=" * 70)
    print(f"""
Dataset cuaca dari {len(df)} kecamatan di Surabaya dan Sidoarjo telah berhasil
dikumpulkan dan divisualisasikan. Data menunjukkan pola {pola.lower()} dengan
suhu rata-rata {mean_temp:.2f}°C dan kelembapan rata-rata {mean_humidity:.2f}%.

Fenomena distribusi suhu mikroklimat urban ini akan dianalisis lebih lanjut
menggunakan metode numerik seperti interpolasi, regresi, dan diferensiasi
untuk memahami pola Urban Heat Island dan dinamika iklim lokal.
    """)
    print("=" * 70)

if __name__ == "__main__":
    generate_report()
