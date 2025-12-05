import pandas as pd

df = pd.read_excel('hasil_weather_jatim.xlsx')

test_names = ['Bubutan', 'Buduran', 'Simokerto', 'Taman', 'Waru']

print("Checking if kecamatan names exist in dataset:")
print("=" * 60)

for name in test_names:
    found = df[df['Kecamatan'] == name]
    print(f'\n{name}: {len(found)} matches')
    if len(found) > 0:
        print(found[['Kecamatan', 'Lokasi_Teridentifikasi', 'Suhu_C', 'Error']].to_string(index=False))
