
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2. Baca dataset CSV
data = pd.read_csv('nilai_siswa.csv')

# 3. Tampilkan informasi dasar
print("=== Informasi Dataset ===")
print(data.info())
print("\n=== 5 Data Pertama ===")
print(data.head())

# 4. Statistik deskriptif
print("\n=== Statistik Deskriptif ===")
print(data.describe())

# 5. Rata-rata, Median, dan Modus
print("\n=== Nilai Statistik ===")
print("Rata-rata:", data['Nilai'].mean())
print("Median:", data['Nilai'].median())
print("Modus:", data['Nilai'].mode()[0])

# 6. Nilai per mata pelajaran (contoh: Matematika)
print("\n=== Nilai Mata Pelajaran: Matematika ===")
matematika = data[data['Mapel'] == 'Matematika']
print(matematika)

# 7. Nilai maksimum dan minimum per mapel
print("\n=== Nilai Maksimum dan Minimum per Mapel ===")
print(data.groupby('Mapel')['Nilai'].agg(['max', 'min']))

# 8. Grafik rata-rata nilai per mapel
print("\nMenampilkan grafik rata-rata nilai per mapel...")
rata = data.groupby('Mapel')['Nilai'].mean()
rata.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Rata-Rata Nilai per Mapel')
plt.xlabel('Mata Pelajaran')
plt.ylabel('Nilai Rata-Rata')
plt.show()

# 9. Boxplot sebaran nilai per mapel
print("Menampilkan boxplot sebaran nilai...")
sns.boxplot(x='Mapel', y='Nilai', data=data, palette='pastel')
plt.title('Sebaran Nilai per Mata Pelajaran')
plt.show()

# 10. Kesimpulan (manual)
print("\n=== Kesimpulan ===")
print("Dari hasil analisis, kita bisa melihat perbandingan rata-rata dan sebaran nilai tiap mata pelajaran.")
