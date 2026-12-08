# String
# Soal 6

# Minta pengguna mengetik satu kalimat, lalu tampilkan:

# Jumlah kata
# Jumlah huruf vokal (a, i, u, e, o), tidak peduli huruf besar/kecil
# Kalimat terbalik (hint: slicing [::-1])

# Contoh untuk Saya Suka Python: kata 3, vokal 4, terbalik nohtyP akuS ayaS.
s = input("Masukkan kata : ")
kecil = s.lower()
# vokal = s.count("a") + s.count("i") + s.count("e") + s.count("u") + s.count("o")
vokal = sum(kecil.count(v) for v in "aiueo")
slist = s.split()
print("jumlah kata: ", len(slist))
print("vokal : ", vokal)
print("terbalik : ", s[::-1])
