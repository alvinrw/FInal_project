"""
Visualisasi Data Cuaca Surabaya dan Sidoarjo
Tugas 1 - Eksplorasi Data dan Visualisasi Awal
Komputasi Numerik
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import sys

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Configuration
INPUT_FILE = "../data/data_surabaya.xlsx"
OUTPUT_SCATTER = "../gambar/visualisasi_scatter.png"
OUTPUT_LINE = "../gambar/visualisasi_line.png"
OUTPUT_COMBINED = "../gambar/visualisasi_combined.png"

def setup_plot_style():
    """Setup style untuk plot yang lebih menarik"""
    plt.style.use('seaborn-v0_8-darkgrid')
    plt.rcParams['figure.figsize'] = (12, 6)
    plt.rcParams['font.size'] = 10
    plt.rcParams['axes.labelsize'] = 12
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['xtick.labelsize'] = 9
    plt.rcParams['ytick.labelsize'] = 10

def create_visualizations():
    """
    Membuat visualisasi data cuaca dalam bentuk scatter dan line plot
    """
    print("=" * 60)
    print("Visualisasi Data Cuaca - Surabaya")
    print("=" * 60)
    
    # Check if input file exists
    if not os.path.exists(INPUT_FILE):
        print(f"\nERROR: File {INPUT_FILE} tidak ditemukan!")
        print("Jalankan filter_data.py terlebih dahulu.")
        return
    
    # Read data
    print(f"\nMembaca data dari: {INPUT_FILE}")
    df = pd.read_excel(INPUT_FILE)
    
    print(f"Total data: {len(df)} kecamatan")
    
    # Prepare data for plotting
    df = df.sort_values('Suhu_C')
    df['Index'] = range(1, len(df) + 1)
    
    setup_plot_style()
    
    # ========== SCATTER PLOT ==========
    print("\n1. Membuat scatter plot...")
    fig, ax = plt.subplots(figsize=(14, 7))
    
    # Create scatter plot with color based on temperature
    scatter = ax.scatter(df['Index'], df['Suhu_C'], 
                        c=df['Suhu_C'], 
                        cmap='coolwarm', 
                        s=150, 
                        alpha=0.7,
                        edgecolors='black',
                        linewidth=1.5)
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Suhu (°C)', rotation=270, labelpad=20)
    
    # Labels and title
    ax.set_xlabel('Urutan Kecamatan (diurutkan berdasarkan suhu)', fontweight='bold')
    ax.set_ylabel('Suhu (°C)', fontweight='bold')
    ax.set_title('Distribusi Suhu di Wilayah Surabaya dan Sidoarjo\n(Scatter Plot)', 
                 fontweight='bold', fontsize=16, pad=20)
    
    # Add grid
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Add mean line
    mean_temp = df['Suhu_C'].mean()
    ax.axhline(y=mean_temp, color='red', linestyle='--', linewidth=2, 
               label=f'Rata-rata: {mean_temp:.2f}°C', alpha=0.7)
    ax.legend(loc='upper left', fontsize=11)
    
    # Add annotations for min and max
    min_idx = df['Suhu_C'].idxmin()
    max_idx = df['Suhu_C'].idxmax()
    
    ax.annotate(f"Min: {df.loc[min_idx, 'Suhu_C']:.1f}°C\n{df.loc[min_idx, 'Kecamatan']}", 
                xy=(df.loc[min_idx, 'Index'], df.loc[min_idx, 'Suhu_C']),
                xytext=(10, -30), textcoords='offset points',
                bbox=dict(boxstyle='round,pad=0.5', fc='lightblue', alpha=0.7),
                arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))
    
    ax.annotate(f"Max: {df.loc[max_idx, 'Suhu_C']:.1f}°C\n{df.loc[max_idx, 'Kecamatan']}", 
                xy=(df.loc[max_idx, 'Index'], df.loc[max_idx, 'Suhu_C']),
                xytext=(10, 20), textcoords='offset points',
                bbox=dict(boxstyle='round,pad=0.5', fc='lightcoral', alpha=0.7),
                arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))
    
    plt.tight_layout()
    plt.savefig(OUTPUT_SCATTER, dpi=300, bbox_inches='tight')
    print(f"   ✓ Scatter plot disimpan: {OUTPUT_SCATTER}")
    plt.close()
    
    # ========== LINE PLOT ==========
    print("2. Membuat line plot...")
    fig, ax = plt.subplots(figsize=(14, 7))
    
    # Create line plot
    ax.plot(df['Index'], df['Suhu_C'], 
            marker='o', 
            linewidth=2.5, 
            markersize=8,
            color='#2E86AB',
            markerfacecolor='#A23B72',
            markeredgecolor='black',
            markeredgewidth=1.5,
            label='Suhu per Kecamatan')
    
    # Fill area under the curve
    ax.fill_between(df['Index'], df['Suhu_C'], alpha=0.3, color='#2E86AB')
    
    # Labels and title
    ax.set_xlabel('Urutan Kecamatan (diurutkan berdasarkan suhu)', fontweight='bold')
    ax.set_ylabel('Suhu (°C)', fontweight='bold')
    ax.set_title('Tren Suhu di Wilayah Surabaya dan Sidoarjo\n(Line Plot)', 
                 fontweight='bold', fontsize=16, pad=20)
    
    # Add grid
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Add mean line
    ax.axhline(y=mean_temp, color='red', linestyle='--', linewidth=2, 
               label=f'Rata-rata: {mean_temp:.2f}°C', alpha=0.7)
    
    # Add standard deviation band
    std_temp = df['Suhu_C'].std()
    ax.axhspan(mean_temp - std_temp, mean_temp + std_temp, 
               alpha=0.2, color='yellow', 
               label=f'±1 Std Dev ({std_temp:.2f}°C)')
    
    ax.legend(loc='upper left', fontsize=11)
    
    plt.tight_layout()
    plt.savefig(OUTPUT_LINE, dpi=300, bbox_inches='tight')
    print(f"   ✓ Line plot disimpan: {OUTPUT_LINE}")
    plt.close()
    
    # ========== COMBINED PLOT ==========
    print("3. Membuat combined plot (scatter + line + humidity)...")
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
    
    # Top plot: Temperature
    ax1.plot(df['Index'], df['Suhu_C'], 
             marker='o', linewidth=2, markersize=7,
             color='#E63946', label='Suhu')
    ax1.fill_between(df['Index'], df['Suhu_C'], alpha=0.2, color='#E63946')
    ax1.axhline(y=mean_temp, color='blue', linestyle='--', linewidth=1.5, 
                label=f'Rata-rata: {mean_temp:.2f}°C', alpha=0.6)
    ax1.set_ylabel('Suhu (°C)', fontweight='bold')
    ax1.set_title('Analisis Suhu dan Kelembapan - Surabaya & Sidoarjo', 
                  fontweight='bold', fontsize=16, pad=20)
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.legend(loc='upper left')
    
    # Bottom plot: Humidity
    mean_humidity = df['Kelembapan'].mean()
    ax2.plot(df['Index'], df['Kelembapan'], 
             marker='s', linewidth=2, markersize=7,
             color='#457B9D', label='Kelembapan')
    ax2.fill_between(df['Index'], df['Kelembapan'], alpha=0.2, color='#457B9D')
    ax2.axhline(y=mean_humidity, color='orange', linestyle='--', linewidth=1.5, 
                label=f'Rata-rata: {mean_humidity:.2f}%', alpha=0.6)
    ax2.set_xlabel('Urutan Kecamatan (diurutkan berdasarkan suhu)', fontweight='bold')
    ax2.set_ylabel('Kelembapan (%)', fontweight='bold')
    ax2.grid(True, alpha=0.3, linestyle='--')
    ax2.legend(loc='upper left')
    
    plt.tight_layout()
    plt.savefig(OUTPUT_COMBINED, dpi=300, bbox_inches='tight')
    print(f"   ✓ Combined plot disimpan: {OUTPUT_COMBINED}")
    plt.close()
    
    # ========== SUMMARY ==========
    print("\n" + "=" * 60)
    print("Analisis Pola Data")
    print("=" * 60)
    
    # Calculate statistics
    temp_range = df['Suhu_C'].max() - df['Suhu_C'].min()
    
    print(f"\nSTATISTIK SUHU:")
    print(f"   - Rata-rata: {mean_temp:.2f}°C")
    print(f"   - Minimum: {df['Suhu_C'].min():.2f}°C")
    print(f"   - Maksimum: {df['Suhu_C'].max():.2f}°C")
    print(f"   - Range: {temp_range:.2f}°C")
    print(f"   - Standar Deviasi: {std_temp:.2f}°C")
    
    print(f"\nSTATISTIK KELEMBAPAN:")
    print(f"   - Rata-rata: {mean_humidity:.2f}%")
    print(f"   - Minimum: {df['Kelembapan'].min():.2f}%")
    print(f"   - Maksimum: {df['Kelembapan'].max():.2f}%")
    print(f"   - Range: {df['Kelembapan'].max() - df['Kelembapan'].min():.2f}%")
    
    print(f"\nPOLA DATA:")
    if temp_range < 2:
        print("   - Pola: STABIL - Suhu relatif konstan di seluruh wilayah")
    elif temp_range < 5:
        print("   - Pola: FLUKTUATIF RENDAH - Variasi suhu kecil antar wilayah")
    else:
        print("   - Pola: FLUKTUATIF - Terdapat variasi suhu yang signifikan")
    
    # Correlation
    correlation = df['Suhu_C'].corr(df['Kelembapan'])
    print(f"\nKORELASI:")
    print(f"   - Korelasi Suhu-Kelembapan: {correlation:.3f}")
    if correlation < -0.5:
        print("   - Interpretasi: Korelasi negatif kuat (suhu tinggi -> kelembapan rendah)")
    elif correlation > 0.5:
        print("   - Interpretasi: Korelasi positif kuat (suhu tinggi -> kelembapan tinggi)")
    else:
        print("   - Interpretasi: Korelasi lemah/tidak ada hubungan linear yang kuat")
    
    print("\n" + "=" * 60)
    print("Visualisasi selesai!")
    print("=" * 60)
    
    return df

if __name__ == "__main__":
    try:
        create_visualizations()
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
