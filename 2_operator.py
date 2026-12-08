# Operator
# Soal 2

# Buat program kalkulator mini: minta 2 angka (boleh desimal), 
# lalu tampilkan hasil tambah, kurang, kali, bagi, dan sisa bagi (%) dengan f-string.

# Contoh output untuk 7 dan 2:

# 7.0 + 2.0 = 9.0
# 7.0 - 2.0 = 5.0
# ...

# a = float(input("a : "))
# b = float(input("b : "))

# hasil = print(f"#### Hasil Operasi #### \npertambahan : {a + b} \npengurangan : {a - b} \nperkalian : {a * b} \npembagian : {a / b} \nbagi bulat : {a // b} \nsisa bagi : {a % b} \npangkat : {a ** b}")

# print(hasil)

a = float(input("a : "))
b = float(input("b : "))

tambah = a + b
kurang = a - b 
kali = a * b
bagi = a / b
bagi_bulat = a // b
sisa_bagi = a % b
pangkat = a ** b

hasil = print(f"pertambahan : {tambah} \npengurangan : {kurang} \nperkalian : {kali} \npembagian : {bagi} \nbagi bulat : {bagi_bulat} \nsisa bagi : {sisa_bagi} \npangkat : {pangkat}")
