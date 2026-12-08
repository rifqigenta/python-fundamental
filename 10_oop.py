# class Produk:
#   def __init__(self, nama, harga, stok=0): # dijalankan saat objek dibuat
#     self.nama = nama
#     self.harga = harga
#     self.stok = stok
    
#   def jual(self, jumlah):
#     if jumlah > self.stok: 
#       return False
#     self.stok -= jumlah
#     return True
  
#   def info(self):
#     return f"{self.nama} - Rp.{self.harga:,} (stok {self.stok})"

# p = Produk("Kopi", 15000, 10)
# p.jual(21)
# print(p.info())

# Inheritence
# class ProdukDigital(Produk):
#   def __init__(self, nama, harga):
#     super().__init__(nama, harga, stok=999999) # panggil __init__ induk
  
#   def info(self): # menimpa method induk
#     return f"[Digital] {super().info()}"

class Akun:
  def __init__(self, username, saldo=0):
    self.username = username
    self.saldo = saldo
    
  def setor(self, jumlah):
    if jumlah <= 0:
      return False
    self.saldo += jumlah
    return True
  
  def tarik(self, jumlah):
    if jumlah <= 0 or jumlah > self.saldo:
      return False
    else:
      self.saldo -= jumlah
    return True
  
  def info(self):
    return f"Jumlah saldo di rekening {self.username} sebesar Rp.{self.saldo:,}"
  
a = Akun("budi", 50000)
print(a.tarik(70000))
print(a.setor(25000))
print(a.info())