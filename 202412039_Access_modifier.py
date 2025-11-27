class ProgramStudi:
    # 1. Atribut
    def __init__(self, kode, ketua):
        self.kode = kode              # public
        self._ketua = ketua           # protected (konvensi)
        self.__anggaran = 5000000000   # private (name mangling)

    # --- Bagian 2: Getter & Setter untuk Atribut Protected (_ketua) ---
    
    # 7. Getter protected
    def get_ketua(self):
        return self._ketua

    # 11. Setter protected
    def set_ketua(self, nama_baru):
        if not nama_baru:
            raise ValueError("Nama ketua tidak boleh kosong.")
        self._ketua = nama_baru

    # --- Bagian 3: Getter, Setter, dan Metode untuk Atribut Private (__anggaran) ---
    
    # 17. Getter private (wajib karena __anggaran private)
    def get_anggaran(self):
        return self.__anggaran

    # 21. Setter private (Mengubah semua nilai anggaran, dengan validasi)
    def set_anggaran(self, nilai):
        if nilai < 0:
            raise ValueError("Anggaran tidak boleh negatif.")
        self.__anggaran = nilai

    # 27. Metode untuk memodifikasi anggaran (Mengurangi anggaran)
    def kurangi_anggaran(self, jumlah):
        if jumlah < 0:
            raise ValueError("Jumlah harus positif.")
        
        # 30. Cek batas
        if jumlah > self.__anggaran:
            raise ValueError("Anggaran tidak mencukupi.")
        
        # 32. Perubahan nilai
        self.__anggaran -= jumlah
        return self.__anggaran # Mengembalikan anggaran tersisa

# 35. Contoh penggunaan
if __name__ == "__main__":
    # 37. Inisialisasi objek
    ps = ProgramStudi("TI", "Pak Wayan")

    # 39. Akses nilai awal
    print("Kode:", ps.kode)
    print("Ketua Prodi:", ps.get_ketua())
    print("Anggaran:", ps.get_anggaran())
    print("-" * 20)

    # 42. Mengubah ketua prodi menggunakan Setter
    ps.set_ketua("Bu Diah")
    print("Ketua Prodi (baru):", ps.get_ketua())

    # 45. Mengurangi anggaran menggunakan metode
    jumlah_kurangi = 10000000 # 10 Juta
    ps.kurangi_anggaran(jumlah_kurangi)
    print("Anggaran Tersisa:", ps.get_anggaran())