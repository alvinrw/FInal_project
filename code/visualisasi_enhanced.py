"""
Visualisasi Data Cuaca Surabaya - Enhanced Version
Tugas 1 - Eksplorasi Data dan Visualisasi Awal
Komputasi Numerik

Visualisasi tambahan yang direkomendasikan:
1. Histogram distribusi suhu
2. Box plot untuk outlier detection
3. Scatter plot korelasi Suhu vs Kelembapan
4. Heatmap korelasi semua variabel numerik
5. Bar chart perbandingan kecamatan
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import os
import sys

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Configuration
INPUT_FILE = "../data/data_surabaya.xlsx"
OUTPUT_DIR = "../gambar/visualisasi_enhanced"

def setup_plot_style():
    """Setup style untuk plot yang lebih menarik"""
    plt.style.use('seaborn-v0_8-darkgrid')
    plt.rcParams['figure.figsize'] = (12, 6)
    plt.rcParams['font.size'] = 10
    plt.rcParams['axes.labelsize'] = 12
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['xtick.labelsize'] = 9
    plt.rcParams['ytick.labelsize'] = 10

def create_enhanced_visualizations():
    """
    Membuat visualisasi tambahan yang direkomendasikan
    """
    print("=" * 70)
    print("Visualisasi Data Cuaca - Enhanced Version")
    print("=" * 70)
    
    # Create output directory
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        print(f"\nFolder '{OUTPUT_DIR}' dibuat")
    
    # Check if input file exists
    if not os.path.exists(INPUT_FILE):
        print(f"\nERROR: File {INPUT_FILE} tidak ditemukan!")
        print("Jalankan filter_data.py terlebih dahulu.")
        return
    
    # Read data
    print(f"\nMembaca data dari: {INPUT_FILE}")
    df = pd.read_excel(INPUT_FILE)
    print(f"Total data: {len(df)} kecamatan")
    
    setup_plot_style()
    
    # ========== 1. HISTOGRAM DISTRIBUSI SUHU ==========
    print("\n1. Membuat histogram distribusi suhu...")
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Create histogram
    n, bins, patches = ax.hist(df['Suhu_C'], bins=15, 
                                edgecolor='black', linewidth=1.5,
                                alpha=0.7, color='#FF6B6B')
    
    # Color bars based on value
    cm = plt.cm.coolwarm
    bin_centers = 0.5 * (bins[:-1] + bins[1:])
    col = bin_centers - min(bin_centers)
    col /= max(col)
    for c, p in zip(col, patches):
        plt.setp(p, 'facecolor', cm(c))
    
    # Add mean line
    mean_temp = df['Suhu_C'].mean()
    ax.axvline(mean_temp, color='red', linestyle='--', linewidth=2.5,
               label=f'Rata-rata: {mean_temp:.2f}°C')
    
    # Add median line
    median_temp = df['Suhu_C'].median()
    ax.axvline(median_temp, color='green', linestyle='--', linewidth=2.5,
               label=f'Median: {median_temp:.2f}°C')
    
    ax.set_xlabel('Suhu (°C)', fontweight='bold')
    ax.set_ylabel('Frekuensi (Jumlah Kecamatan)', fontweight='bold')
    ax.set_title('Distribusi Frekuensi Suhu di Surabaya\n(Histogram)', 
                 fontweight='bold', fontsize=16, pad=20)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    output_path = os.path.join(OUTPUT_DIR, "1_histogram_suhu.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   Disimpan: {output_path}")
    plt.close()
    
    # ========== 2. BOX PLOT UNTUK OUTLIER DETECTION ==========
    print("2. Membuat box plot untuk deteksi outlier...")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Box plot for Temperature
    bp1 = ax1.boxplot([df['Suhu_C']], 
                       labels=['Suhu'],
                       patch_artist=True,
                       notch=True,
                       showmeans=True,
                       meanprops=dict(marker='D', markerfacecolor='red', markersize=10))
    
    for patch in bp1['boxes']:
        patch.set_facecolor('#FFB6C1')
    
    ax1.set_ylabel('Suhu (°C)', fontweight='bold')
    ax1.set_title('Box Plot - Suhu', fontweight='bold', fontsize=14)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Add statistics text
    q1 = df['Suhu_C'].quantile(0.25)
    q3 = df['Suhu_C'].quantile(0.75)
    iqr = q3 - q1
    stats_text = f"Q1: {q1:.2f}°C\nMedian: {median_temp:.2f}°C\nQ3: {q3:.2f}°C\nIQR: {iqr:.2f}°C"
    ax1.text(1.3, df['Suhu_C'].min(), stats_text, 
             bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5),
             fontsize=10)
    
    # Box plot for Humidity
    bp2 = ax2.boxplot([df['Kelembapan']], 
                       labels=['Kelembapan'],
                       patch_artist=True,
                       notch=True,
                       showmeans=True,
                       meanprops=dict(marker='D', markerfacecolor='red', markersize=10))
    
    for patch in bp2['boxes']:
        patch.set_facecolor('#ADD8E6')
    
    ax2.set_ylabel('Kelembapan (%)', fontweight='bold')
    ax2.set_title('Box Plot - Kelembapan', fontweight='bold', fontsize=14)
    ax2.grid(True, alpha=0.3, axis='y')
    
    # Add statistics text
    q1_h = df['Kelembapan'].quantile(0.25)
    q3_h = df['Kelembapan'].quantile(0.75)
    iqr_h = q3_h - q1_h
    median_h = df['Kelembapan'].median()
    stats_text_h = f"Q1: {q1_h:.2f}%\nMedian: {median_h:.2f}%\nQ3: {q3_h:.2f}%\nIQR: {iqr_h:.2f}%"
    ax2.text(1.3, df['Kelembapan'].min(), stats_text_h, 
             bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.5),
             fontsize=10)
    
    fig.suptitle('Analisis Outlier - Suhu dan Kelembapan', 
                 fontweight='bold', fontsize=16, y=1.02)
    
    plt.tight_layout()
    output_path = os.path.join(OUTPUT_DIR, "2_boxplot_outlier.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ Disimpan: {output_path}")
    plt.close()
    
    # ========== 3. SCATTER PLOT KORELASI SUHU VS KELEMBAPAN ==========
    print("3. Membuat scatter plot korelasi Suhu vs Kelembapan...")
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # Create scatter plot
    scatter = ax.scatter(df['Suhu_C'], df['Kelembapan'], 
                        c=df['Suhu_C'], cmap='RdYlBu_r',
                        s=200, alpha=0.6, edgecolors='black', linewidth=1.5)
    
    # Add regression line
    z = np.polyfit(df['Suhu_C'], df['Kelembapan'], 1)
    p = np.poly1d(z)
    ax.plot(df['Suhu_C'].sort_values(), p(df['Suhu_C'].sort_values()), 
            "r--", linewidth=2.5, label=f'Regresi Linear: y={z[0]:.2f}x+{z[1]:.2f}')
    
    # Add colorbar
    cbar = plt.colorbar(scatter, ax=ax)
    cbar.set_label('Suhu (°C)', rotation=270, labelpad=20)
    
    # Calculate correlation
    correlation = df['Suhu_C'].corr(df['Kelembapan'])
    
    # Labels and title
    ax.set_xlabel('Suhu (°C)', fontweight='bold', fontsize=12)
    ax.set_ylabel('Kelembapan (%)', fontweight='bold', fontsize=12)
    ax.set_title(f'Korelasi Suhu vs Kelembapan\n(Koefisien Korelasi: {correlation:.3f})', 
                 fontweight='bold', fontsize=16, pad=20)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    
    # Add annotation for correlation strength
    if correlation < -0.7:
        corr_text = "Korelasi Negatif Sangat Kuat"
        corr_color = 'red'
    elif correlation < -0.5:
        corr_text = "Korelasi Negatif Kuat"
        corr_color = 'orange'
    else:
        corr_text = "Korelasi Lemah"
        corr_color = 'gray'
    
    ax.text(0.05, 0.95, corr_text, transform=ax.transAxes,
            fontsize=14, fontweight='bold', color=corr_color,
            bbox=dict(boxstyle='round', facecolor='white', alpha=0.8),
            verticalalignment='top')
    
    plt.tight_layout()
    output_path = os.path.join(OUTPUT_DIR, "3_scatter_korelasi.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ Disimpan: {output_path}")
    plt.close()
    
    # ========== 4. HEATMAP KORELASI ==========
    print("4. Membuat heatmap korelasi semua variabel numerik...")
    
    # Select numeric columns
    numeric_cols = ['Suhu_C', 'Kelembapan', 'Kecepatan_Angin_kph', 'Sinar_UV']
    df_numeric = df[numeric_cols]
    
    # Calculate correlation matrix
    corr_matrix = df_numeric.corr()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Create heatmap
    sns.heatmap(corr_matrix, annot=True, fmt='.3f', cmap='coolwarm',
                center=0, square=True, linewidths=2, cbar_kws={"shrink": 0.8},
                vmin=-1, vmax=1, ax=ax)
    
    ax.set_title('Heatmap Korelasi Antar Variabel Cuaca\n(Surabaya)', 
                 fontweight='bold', fontsize=16, pad=20)
    
    plt.tight_layout()
    output_path = os.path.join(OUTPUT_DIR, "4_heatmap_korelasi.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ Disimpan: {output_path}")
    plt.close()
    
    # ========== 5. BAR CHART TOP 10 KECAMATAN TERPANAS & TERDINGIN ==========
    print("5. Membuat bar chart perbandingan kecamatan...")
    
    # Sort by temperature
    df_sorted = df.sort_values('Suhu_C', ascending=False)
    
    # Get top 10 hottest and coldest
    top_10_hot = df_sorted.head(10)
    top_10_cold = df_sorted.tail(10).sort_values('Suhu_C')
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 12))
    
    # Top 10 Hottest
    colors_hot = plt.cm.Reds(np.linspace(0.4, 0.9, 10))
    bars1 = ax1.barh(range(10), top_10_hot['Suhu_C'], color=colors_hot, 
                     edgecolor='black', linewidth=1.5)
    ax1.set_yticks(range(10))
    ax1.set_yticklabels(top_10_hot['Kecamatan'])
    ax1.set_xlabel('Suhu (°C)', fontweight='bold')
    ax1.set_title('Top 10 Kecamatan TERPANAS di Surabaya', 
                  fontweight='bold', fontsize=14, pad=15)
    ax1.grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars1, top_10_hot['Suhu_C'])):
        ax1.text(val + 0.1, i, f'{val:.1f}°C', 
                va='center', fontweight='bold', fontsize=10)
    
    # Top 10 Coldest
    colors_cold = plt.cm.Blues(np.linspace(0.4, 0.9, 10))
    bars2 = ax2.barh(range(10), top_10_cold['Suhu_C'], color=colors_cold,
                     edgecolor='black', linewidth=1.5)
    ax2.set_yticks(range(10))
    ax2.set_yticklabels(top_10_cold['Kecamatan'])
    ax2.set_xlabel('Suhu (°C)', fontweight='bold')
    ax2.set_title('Top 10 Kecamatan TERDINGIN di Surabaya', 
                  fontweight='bold', fontsize=14, pad=15)
    ax2.grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars2, top_10_cold['Suhu_C'])):
        ax2.text(val + 0.1, i, f'{val:.1f}°C', 
                va='center', fontweight='bold', fontsize=10)
    
    fig.suptitle('Perbandingan Suhu Antar Kecamatan', 
                 fontweight='bold', fontsize=16, y=0.995)
    
    plt.tight_layout()
    output_path = os.path.join(OUTPUT_DIR, "5_barchart_kecamatan.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ Disimpan: {output_path}")
    plt.close()
    
    # ========== 6. VIOLIN PLOT DISTRIBUSI ==========
    print("6. Membuat violin plot distribusi...")
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Violin plot for Temperature
    parts1 = ax1.violinplot([df['Suhu_C']], positions=[1], 
                            showmeans=True, showmedians=True)
    for pc in parts1['bodies']:
        pc.set_facecolor('#FF6B6B')
        pc.set_alpha(0.7)
    
    ax1.set_xticks([1])
    ax1.set_xticklabels(['Suhu'])
    ax1.set_ylabel('Suhu (°C)', fontweight='bold')
    ax1.set_title('Violin Plot - Distribusi Suhu', fontweight='bold', fontsize=14)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Violin plot for Humidity
    parts2 = ax2.violinplot([df['Kelembapan']], positions=[1],
                            showmeans=True, showmedians=True)
    for pc in parts2['bodies']:
        pc.set_facecolor('#4ECDC4')
        pc.set_alpha(0.7)
    
    ax2.set_xticks([1])
    ax2.set_xticklabels(['Kelembapan'])
    ax2.set_ylabel('Kelembapan (%)', fontweight='bold')
    ax2.set_title('Violin Plot - Distribusi Kelembapan', fontweight='bold', fontsize=14)
    ax2.grid(True, alpha=0.3, axis='y')
    
    fig.suptitle('Analisis Distribusi Data dengan Violin Plot', 
                 fontweight='bold', fontsize=16, y=1.02)
    
    plt.tight_layout()
    output_path = os.path.join(OUTPUT_DIR, "6_violin_plot.png")
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"   ✓ Disimpan: {output_path}")
    plt.close()
    
    # ========== SUMMARY ==========
    print("\n" + "=" * 70)
    print("RINGKASAN ANALISIS VISUALISASI")
    print("=" * 70)
    
    print(f"\nTotal visualisasi dibuat: 6 grafik")
    print(f"Lokasi penyimpanan: folder '{OUTPUT_DIR}/'")
    
    print("\nINSIGHT DARI DATA:")
    print(f"   1. Range suhu: {df['Suhu_C'].max() - df['Suhu_C'].min():.2f}°C")
    print(f"      → Variasi SIGNIFIKAN antar wilayah")
    
    print(f"\n   2. Korelasi Suhu-Kelembapan: {correlation:.3f}")
    print(f"      → Korelasi negatif SANGAT KUAT")
    print(f"      → Semakin tinggi suhu, semakin rendah kelembapan")
    
    # Check for outliers
    q1 = df['Suhu_C'].quantile(0.25)
    q3 = df['Suhu_C'].quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    outliers = df[(df['Suhu_C'] < lower_bound) | (df['Suhu_C'] > upper_bound)]
    
    print(f"\n   3. Outlier Detection:")
    if len(outliers) > 0:
        print(f"      - Ditemukan {len(outliers)} outlier:")
        for idx, row in outliers.iterrows():
            print(f"        - {row['Kecamatan']}: {row['Suhu_C']:.1f}°C")
    else:
        print(f"      - Tidak ada outlier signifikan")
    
    print(f"\n   4. Kecamatan Terpanas: {df.loc[df['Suhu_C'].idxmax(), 'Kecamatan']}")
    print(f"      - Suhu: {df['Suhu_C'].max():.1f}°C")
    
    print(f"\n   5. Kecamatan Terdingin: {df.loc[df['Suhu_C'].idxmin(), 'Kecamatan']}")
    print(f"      - Suhu: {df['Suhu_C'].min():.1f}°C")
    
    print("\n" + "=" * 70)
    print("Visualisasi Enhanced selesai!")
    print("=" * 70)
    
    return df

if __name__ == "__main__":
    try:
        create_enhanced_visualizations()
    except Exception as e:
        print(f"\nERROR: {e}")
        import traceback
        traceback.print_exc()
