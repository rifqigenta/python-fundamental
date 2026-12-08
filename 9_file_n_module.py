# # Tulis file ("w" menimpa, "a" menambah di akhir)
# with open("catatan.txt", "w") as f:
#     f.write("baris 1\n")
#     f.write("baris 2\n")

# # Baca file
# with open("catatan.txt", "r") as f:
#     isi = f.read()               # seluruh isi sebagai satu string

# with open("catatan.txt") as f:
#     for baris in f:              # baca per baris
#         print(baris.strip())     # strip() buang \n di ujung

# # Modul: pakai kode orang lain
# import random, math
# random.randint(1, 6)             # acak 1-6
# math.sqrt(16)                    # 4.0
# from datetime import date
# date.today()

catatan = input("Tulis catatan: ")

with open("catatan.txt", "a") as f:
    f.write(catatan + "\n")

try:
    with open("catatan.txt") as f:
        for no, baris in enumerate(f, 1):
            print(f"{no}. {baris.strip()}")
except FileNotFoundError:
    print("Belum ada catatan")