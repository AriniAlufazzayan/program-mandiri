# ==============================
# Class Induk (Parent Class)
# ==============================
class Produk:
    def __init__(self, nama, harga):
        self.__nama = nama        # Encapsulation
        self.__harga = harga

    def get_nama(self):
        return self.__nama

    def get_harga(self):
        return self.__harga

    def tampilkan_info(self):
        return f"Produk: {self.__nama}, Harga: Rp{self.__harga}"


# ==============================
# Class Turunan (Inheritance)
# ==============================
class ProdukMakanan(Produk):
    def __init__(self, nama, harga, kategori):
        super().__init__(nama, harga)
        self.kategori = kategori

    # Polymorphism
    def tampilkan_info(self):
        return f"Produk: {self.get_nama()}, Kategori: {self.kategori}, Harga: Rp{self.get_harga()}"


# ==============================
# Object
# ==============================
produk1 = ProdukMakanan("Pisang Coklat", 10000, "Snack")
produk2 = ProdukMakanan("Kopi Susu", 15000, "Minuman")

# ==============================
# Output Program
# ==============================
print("=== DAFTAR PRODUK ===")
print(produk1.tampilkan_info())
print(produk2.tampilkan_info())
