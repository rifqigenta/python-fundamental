# Function
# Soal 7

# Buat 3 fungsi:

# is_genap(n) mengembalikan True/False
# hitung_vokal(teks) mengembalikan jumlah vokal (pakai logika Soal 6)
# rata_rata(daftar) mengembalikan rata-rata list angka. Kalau list kosong, kembalikan 0.

def is_genap(n):
    if n % 2 == 0:
        return True

def hitung_vokal(teks):
    normalize = teks.lower()
    return sum(normalize.count(v) for v in "aiueo")

def rata_rata(daftar):
    if not daftar:
        return 0
    return sum(daftar) / len(daftar)
        

print(is_genap(4))
print(hitung_vokal("Apel Itu Enak"))
print(rata_rata([80,65,90]))
print(rata_rata([]))