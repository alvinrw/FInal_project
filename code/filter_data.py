"""
Filter Data Cuaca untuk Wilayah Surabaya dan Sidoarjo
Tugas 1 - Eksplorasi Data dan Visualisasi Awal
"""

import pandas as pd
import os
import sys

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Configuration
INPUT_FILE = "../data/hasil_weather_jatim.xlsx"
OUTPUT_FILE = "../data/data_surabaya.xlsx"

# Daftar kecamatan di Surabaya saja (maksimal 30 data)
# Disesuaikan dengan format nama di API
KECAMATAN_SURABAYA = [
    'Asem Rowo', 'Asemrowo', 'Benowo', 'Bubutan', 'Bulak', 'Dukuh Pakis', 'Gayungan',
    'Genteng', 'Gubeng', 'Gunung Anyar', 'Jambangan', 'Karang Pilang',
    'Kenjeran', 'Krembangan', 'Lakarsantri', 'Mulyorejo', 'Pabean Cantian', 'Pabean Cantikan',
    'Pakal', 'Rungkut', 'Sambikerep', 'Sambi Kerep', 'Sawahan', 'Semampir', 'Simokerto',
    'Sukolilo', 'Sukomanunggal', 'Tambaksari', 'Tandes', 'Tegalsari',
    'Tenggilis Mejoyo', 'Wiyung', 'Wonocolo', 'Wonokromo'
]

# Hanya Surabaya, tidak termasuk Sidoarjo
ALL_KECAMATAN = KECAMATAN_SURABAYA

def filter_surabaya_sidoarjo():
    """
    Filter data cuaca untuk wilayah Surabaya saja (maksimal 30 data)
    """
    print("=" * 60)
    print("Filter Data Cuaca - Surabaya")
    print("=" * 60)
    
    # Check if input file exists
    if not os.path.exists(INPUT_FILE):
        print(f"\nERROR: File {INPUT_FILE} tidak ditemukan!")
        print("Jalankan Main.py terlebih dahulu untuk generate data cuaca.")
        return
    
    # Read data
    print(f"\nMembaca data dari: {INPUT_FILE}")
    df = pd.read_excel(INPUT_FILE)
    
    print(f"Total data awal: {len(df)} kecamatan")
    
    # Filter untuk kecamatan di Surabaya saja
    filtered_df = df[df['Kecamatan'].isin(ALL_KECAMATAN)]
    
    # Remove rows with errors (handle NaN values)
    filtered_df = filtered_df[filtered_df['Error'].fillna("") == ""]
    
    # Remove rows with missing temperature data
    filtered_df = filtered_df[filtered_df['Suhu_C'].notna()]
    
    print(f"Data setelah filter: {len(filtered_df)} kecamatan")
    
    # Display the filtered data
    print("\n" + "-" * 60)
    print("Data yang terfilter:")
    print("-" * 60)
    print(filtered_df[['Kecamatan', 'Lokasi_Teridentifikasi', 'Suhu_C', 'Kelembapan', 'Kondisi_Cuaca']].to_string(index=False))
    
    # Save to Excel
    filtered_df.to_excel(OUTPUT_FILE, index=False)
    print(f"\n[OK] Data berhasil disimpan ke: {OUTPUT_FILE}")
    
    # Summary statistics
    print("\n" + "=" * 60)
    print("Statistik Data")
    print("=" * 60)
    print(f"Jumlah data: {len(filtered_df)}")
    print(f"Suhu rata-rata: {filtered_df['Suhu_C'].mean():.2f}°C")
    print(f"Suhu minimum: {filtered_df['Suhu_C'].min():.2f}°C")
    print(f"Suhu maksimum: {filtered_df['Suhu_C'].max():.2f}°C")
    print(f"Kelembapan rata-rata: {filtered_df['Kelembapan'].mean():.2f}%")
    print("=" * 60)
    
    return filtered_df

if __name__ == "__main__":
    try:
        filter_surabaya_sidoarjo()
    except Exception as e:
        print(f"\nERROR: {e}")
        raise
