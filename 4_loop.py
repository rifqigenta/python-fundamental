# Perulangan
# Soal 4

# Buat program yang meminta angka n, lalu:

# Menampilkan jumlah semua angka dari 1 sampai n.
# Menampilkan semua bilangan genap dari 1 sampai n dalam satu baris, contoh: 2 4 6 8 10.

# n = int(input("Masukkan angka : "))

# total = 0 
# for i in range(1, n + 1):
#     total += i
#     if i % 2 == 0:
#         print(i, end=" ")
# print()
# print("Jumlah: ", total)


val = int(input("Masukkan angka : "))

total = 0 
for i in range(1, val + 1):
  total += i
  if i % 2 == 0:
    print(i, end=" ")
print()
print("Jumlah : ", total)