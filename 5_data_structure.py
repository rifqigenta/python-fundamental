# Struktur Data 
# Soal 5

# Diberikan:

# python
# nilai = [80, 65, 90, 55, 75]

# Tanpa mengubah list-nya, tampilkan:

# Rata-rata nilai (hint: sum() dan len())
# Nilai tertinggi dan terendah (hint: max(), min())
# List baru berisi nilai yang lulus (≥ 70), pakai list comprehension

# Hasil yang diharapkan: rata-rata 73.0, tertinggi 90, terendah 55, lulus [80, 90, 75].

nilai = [80, 65, 90, 55, 75]
avg = sum(nilai) / len(nilai)
highest = max(nilai)
lowest = min(nilai)
passed = [x for x in nilai if x >= 70]

print(f"rata-rata: {avg} \ntertinggi: {highest} \nterendah: {lowest} \nlulus: {passed}")
