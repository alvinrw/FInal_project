"""
Buat subset data untuk memenuhi requirement tugas (10-30 data)
Pilih 25 kecamatan dengan variasi suhu yang menarik
"""

import pandas as pd
import sys

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

INPUT_FILE = "data_surabaya_sidoarjo.xlsx"
OUTPUT_FILE = "data_subset_25.xlsx"
TARGET_SIZE = 25

def create_subset():
    print("=" * 60)
    print("Membuat Subset Data (25 Kecamatan)")
    print("=" * 60)
    
    df = pd.read_excel(INPUT_FILE)
    print(f"\nTotal data awal: {len(df)} kecamatan")
    
    # Strategi: Ambil data dengan variasi suhu yang menarik
    # 1. Ambil semua data dengan suhu ekstrem (min dan max)
    # 2. Ambil sample dari data dengan suhu normal
    
    # Identifikasi data ekstrem
    mean_temp = df['Suhu_C'].mean()
    std_temp = df['Suhu_C'].std()
    
    # Data dengan suhu di luar 1 standar deviasi
    extreme_data = df[
        (df['Suhu_C'] < mean_temp - std_temp) | 
        (df['Suhu_C'] > mean_temp + std_temp)
    ]
    
    # Data normal
    normal_data = df[
        (df['Suhu_C'] >= mean_temp - std_temp) & 
        (df['Suhu_C'] <= mean_temp + std_temp)
    ]
    
    print(f"Data ekstrem: {len(extreme_data)} kecamatan")
    print(f"Data normal: {len(normal_data)} kecamatan")
    
    # Hitung berapa data normal yang perlu diambil
    n_normal_needed = TARGET_SIZE - len(extreme_data)
    
    if n_normal_needed > 0:
        # Sample secara merata dari data normal
        normal_sample = normal_data.sample(n=min(n_normal_needed, len(normal_data)), random_state=42)
    else:
        normal_sample = pd.DataFrame()
    
    # Gabungkan
    subset_df = pd.concat([extreme_data, normal_sample]).sort_values('Suhu_C')
    
    print(f"\nTotal subset: {len(subset_df)} kecamatan")
    print(f"Range suhu: {subset_df['Suhu_C'].min():.2f}°C - {subset_df['Suhu_C'].max():.2f}°C")
    
    # Save
    subset_df.to_excel(OUTPUT_FILE, index=False)
    print(f"\n[OK] Subset disimpan ke: {OUTPUT_FILE}")
    
    print("\n" + "-" * 60)
    print("Daftar Kecamatan dalam Subset:")
    print("-" * 60)
    for idx, row in subset_df.iterrows():
        print(f"{idx+1:2d}. {row['Kecamatan']:25s} - Suhu: {row['Suhu_C']:5.2f}°C, Kelembapan: {row['Kelembapan']:5.1f}%")
    
    print("\n" + "=" * 60)
    print("Subset berhasil dibuat!")
    print("=" * 60)
    print("\nCatatan:")
    print("- Untuk tugas, gunakan file: data_subset_25.xlsx")
    print("- Atau gunakan file lengkap: data_surabaya_sidoarjo.xlsx (49 data)")
    print("- Keduanya valid, tergantung preferensi dosen")

if __name__ == "__main__":
    create_subset()
