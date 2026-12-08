# Percabangan
# Soal 3

# Minta nilai angka (0-100), lalu tampilkan grade:

# 85 ke atas: A
# 70-84: B
# 55-69: C
# di bawah 55: D
# nilai = float(input("Masukkan nilai : "))

# if nilai < 0 or nilai > 100:
#     print("Nilai tidak valid")
# elif nilai >= 85:
#     print("A")
# elif nilai >= 70:
#     print("B")
# elif nilai >= 55:
#     print("C")
# else:
#     print("D")

nilai = float(input("Masukkan nilai kamu : "))

if nilai < 0 or nilai > 100:
  print("Nilai tidak valid")
else:
  if nilai >= 85:
    print("A")
  elif nilai >= 70:
    print("B")
  elif nilai >= 55:
    print("C")
  else:
    print("D")