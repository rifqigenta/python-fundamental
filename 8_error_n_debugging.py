# try:
#   angka = int(input("Angka : "))
#   print(10 / angka)
# except ValueError:
#   print("Input bukan angka!")
# except ZeroDivisionError:
#   print("Tidak bisa bagi nol!")
# else:
#   print("Sukses")
# finally:
#   print("Selesai")

# Soal 8

# Buat fungsi baca_angka(pesan) yang terus meminta input sampai pengguna memasukkan angka valid (boleh desimal), lalu mengembalikannya sebagai float.

# Lalu buat program pembagian yang memakainya:

# Minta a dan b lewat baca_angka.
# Jika b == 0, tampilkan Tidak bisa bagi nol. Kalau tidak, tampilkan hasil a / b.

# Uji dengan input abc, lalu 5, lalu 0, dan pastikan program tidak crash.

# ATAU KAYA GINI 
# def baca_angka():
#   while True:
#     try:
#       a = float(input("Masukkan angka A : "))
#       b = float(input("Masukkan angka B : "))
#       print("Hasil : ", a / b)
#       break
#     except ValueError:
#       print("Ulangi, Input harus angka.")
#     except ZeroDivisionError:
#       print("Tidak bisa bagi nol")

# baca_angka()

# ATAU KAYA GINI
def baca_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Ulangi, harus angka.")

a = baca_angka("Masukkan A : ")
b = baca_angka("Masukkan B : ")

if b == 0:
    print("Tidak bisa bagi nol")
else:
    print(f"Hasil: {a / b}")