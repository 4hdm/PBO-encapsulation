from datetime import datetime, timedelta

# 1. Definisi Class

### 1.1 Class Buku
class Buku:
    def __init__(self, judul, penulis, kode_buku, stok=5, lokasi_rak="A01"):
        # Public Attributes
        self.judul = judul
        self.penulis = penulis
        self.kode_buku = kode_buku
        
        # Protected Attribute (Konvensi: _stok)
        self._stok = stok
        
        # Private Attribute (Name Mangling: __lokasi_rak)
        self.__lokasi_rak = lokasi_rak

    # Methods Class Buku
    
    # 2.a.1. Getter/Setter Lokasi Rak (Mengakses Private Attribute)
    def get_lokasi_rak(self):
        """Getter untuk atribut private __lokasi_rak."""
        return self.__lokasi_rak

    def set_lokasi_rak(self, lokasi_baru):
        """Setter untuk atribut private __lokasi_rak."""
        print(f"Mengubah lokasi rak buku {self.judul} dari {self.__lokasi_rak} menjadi {lokasi_baru}")
        self.__lokasi_rak = lokasi_baru

    # 2.a.2. Tambah Stok
    def tambah_stok(self, jumlah=1):
        """Menambah stok buku."""
        self._stok += jumlah
        print(f"Stok buku '{self.judul}' ditambah {jumlah}. Stok sekarang: {self._stok}")

    # 2.a.3. Kurangi Stok
    def kurangi_stok(self):
        """Mengurangi stok buku saat dipinjam."""
        if self._stok > 0:
            self._stok -= 1
            return True
        else:
            print(f" ERROR: Stok buku '{self.judul}' habis.")
            return False

    def info_buku(self):
        """Menampilkan informasi detail buku."""
        # Akses protected attribute _stok secara internal
        return f"[{self.kode_buku}] '{self.judul}' oleh {self.penulis} | Stok: {self._stok} | Rak: {self.get_lokasi_rak()}"

### 1.2 Class Peminjaman (Relasi Association dengan Buku)
class Peminjaman:
    def __init__(self, kode_buku):
        # Public Attributes
        self.kode_buku = kode_buku # Association (Mengenal kode buku)
        self.tanggal_pinjam = datetime.now()
        # Contoh tanggal kembali: 7 hari dari tanggal pinjam
        self.tanggal_kembali = self.tanggal_pinjam + timedelta(days=7) 
        self.status = "Dipinjam"

    # 2.c. Metode info_peminjaman()
    def info_peminjaman(self):
        """Menampilkan detail status peminjaman."""
        tgl_pinjam = self.tanggal_pinjam.strftime("%d-%m-%Y")
        tgl_kembali = self.tanggal_kembali.strftime("%d-%m-%Y")
        return f"Buku: [{self.kode_buku}] | Pinjam: {tgl_pinjam} | Kembali Maks: {tgl_kembali} | Status: {self.status}"

### 1.3 Class Anggota (Relasi Aggregation dengan Peminjaman)
class Anggota:
    def __init__(self, id_anggota, nama, maks_pinjam=3, status_aktif=True):
        # Public Attributes
        self.id_anggota = id_anggota
        self.nama = nama
        
        # Protected Attribute (Konvensi: _maks_pinjam)
        self._maks_pinjam = maks_pinjam
        
        # Private Attribute (Name Mangling: __status_aktif)
        self.__status_aktif = status_aktif
        
        # Aggregation: daftar_peminjaman (Dapat menampung objek Peminjaman)
        self.daftar_peminjaman = []

    # Methods Class Anggota
    
    # 2.b.1. Getter/Setter Status (Mengakses Private Attribute)
    def get_status_aktif(self):
        """Getter untuk atribut private __status_aktif."""
        return "AKTIF" if self.__status_aktif else "TIDAK AKTIF"
    
    def set_status_aktif(self, status_baru: bool):
        """Setter untuk atribut private __status_aktif."""
        self.__status_aktif = status_baru
        print(f"Status keanggotaan {self.nama} diubah menjadi: {self.get_status_aktif()}")

    # 2.b.2. pinjam_buku()
    def pinjam_buku(self, buku: Buku):
        """Memproses peminjaman buku."""
        if not self.__status_aktif:
            print(f" {self.nama} tidak aktif dan tidak bisa meminjam.")
            return

        if len(self.daftar_peminjaman) >= self._maks_pinjam:
            # Akses protected attribute _maks_pinjam
            print(f" {self.nama} telah mencapai batas maksimal peminjaman ({self._maks_pinjam} buku).")
            return

        if buku.kurangi_stok(): # Memanggil method dari Class Buku (Association)
            peminjaman_baru = Peminjaman(buku.kode_buku)
            self.daftar_peminjaman.append(peminjaman_baru) # Aggregation
            print(f" {self.nama} berhasil meminjam '{buku.judul}'.")
            return True
        return False

    # 2.b.3. kembalikan_buku()
    def kembalikan_buku(self, kode_buku, buku_obj: Buku):
        """Memproses pengembalian buku."""
        for pinjam in self.daftar_peminjaman:
            if pinjam.kode_buku == kode_buku and pinjam.status == "Dipinjam":
                pinjam.status = "Dikembalikan"
                buku_obj.tambah_stok() # Menambah stok buku yang dikembalikan
                self.daftar_peminjaman.remove(pinjam)
                print(f" Buku [{kode_buku}] '{buku_obj.judul}' berhasil dikembalikan oleh {self.nama}.")
                return True
        
        print(f" ERROR: Buku dengan kode {kode_buku} tidak ditemukan dalam daftar peminjaman {self.nama} atau sudah dikembalikan.")
        return False

    def info_anggota(self):
        """Menampilkan informasi detail anggota."""
        # Akses private attribute melalui getter
        status = self.get_status_aktif()
        # Akses protected attribute
        return f"Anggota ID: {self.id_anggota} | Nama: {self.nama} | Status: {status} | Maks Pinjam: {self._maks_pinjam}"

### 1.4 Class Perpustakaan (Relasi Composition dengan Buku)
class Perpustakaan:
    def __init__(self, nama):
        self.nama = nama
        # Composition: daftar_buku. Buku tidak bisa ada tanpa Perpustakaan ini.
        self.daftar_buku = {} 
        
    def tambah_buku(self, buku: Buku):
        """Menambahkan objek buku baru ke perpustakaan."""
        self.daftar_buku[buku.kode_buku] = buku
        print(f" Buku '{buku.judul}' ditambahkan ke {self.nama}.")

    def get_buku(self, kode_buku):
        """Mengambil objek buku berdasarkan kode_buku."""
        return self.daftar_buku.get(kode_buku)
    
    def info_perpustakaan(self):
        print(f"\n--- {self.nama} ({len(self.daftar_buku)} Judul Buku) ---")
        for buku in self.daftar_buku.values():
            print(f"- {buku.info_buku()}")
        print("---------------------------------------")


# 2. Instansiasi dan Demonstrasi Program

print("### FASE 1: Inisialisasi Data dan Perpustakaan ###")
# 4.a. Buat 3 buku
buku_a = Buku("Algoritma & Struktur Data", "Rinaldi Munir", "AL001", stok=3, lokasi_rak="R2-K3")
buku_b = Buku("Kisah Tanah Jawa", "Keluarga KTJ", "KT002", stok=1)
buku_c = Buku("Filosofi Teras", "Henry Manampiring", "FI003", stok=5)

# 4.b. Buat 2 anggota
anggota_1 = Anggota("A001", "Budi Santoso", maks_pinjam=2)
anggota_2 = Anggota("A002", "Citra Dewi", maks_pinjam=3)

# 3.c. Relasi Composition: Masukkan buku ke Perpustakaan
perpus = Perpustakaan("Perpus Kota Cerdas")
perpus.tambah_buku(buku_a)
perpus.tambah_buku(buku_b)
perpus.tambah_buku(buku_c)

print("\n### FASE 2: Peminjaman dan Demonstrasi Relasi ###")

# 4.c. Anggota 1 pinjam 2 buku
print(f"\n--- {anggota_1.nama} meminjam ---")
anggota_1.pinjam_buku(buku_a)
anggota_1.pinjam_buku(buku_c)

# Coba pinjam lagi (akan gagal karena batas maksimalnya 2)
anggota_1.pinjam_buku(buku_b) 

# 4.d. Anggota 2 pinjam 1 buku
print(f"\n--- {anggota_2.nama} meminjam ---")
anggota_2.pinjam_buku(buku_b)

# Coba pinjam buku yang stoknya sudah 0
# buku_b.kurangi_stok() # Stok buku_b sekarang 0
# anggota_2.pinjam_buku(buku_b) # Akan gagal

# Demonstrasi Kontrol Akses (Private Attribute di Buku)
print(f"\n--- Demonstrasi Enkapsulasi & Kontrol Akses ---")
print(f"Lokasi Rak buku Awal '{buku_a.judul}': {buku_a.get_lokasi_rak()}")
buku_a.set_lokasi_rak("R1-K1")
print(f"Lokasi Rak buku Baru '{buku_a.judul}': {buku_a.get_lokasi_rak()}")

# Demonstrasi Private Attribute di Anggota
print(f"Status Awal {anggota_2.nama}: {anggota_2.get_status_aktif()}")
anggota_2.set_status_aktif(False)
# Coba pinjam lagi (akan gagal)
anggota_2.pinjam_buku(buku_c)
anggota_2.set_status_aktif(True)


print("\n### FASE 3: Demonstrasi Hasil Akhir ###")

# 5.a. Informasi buku dan stoknya
perpus.info_perpustakaan()

# 5.b. Informasi anggota
print("\n## 5.b. Informasi Anggota ##")
print(anggota_1.info_anggota())
print(anggota_2.info_anggota())

# 5.c. Daftar peminjaman masing-masing anggota
print(f"\n## 5.c. Daftar Peminjaman {anggota_1.nama} (ID: {anggota_1.id_anggota}) ##")
if anggota_1.daftar_peminjaman:
    for pinjam in anggota_1.daftar_peminjaman:
        # Menggunakan Association untuk mendapatkan detail buku
        detail_buku = perpus.get_buku(pinjam.kode_buku)
        print(f" - {pinjam.info_peminjaman()} (Judul: {detail_buku.judul})")
else:
    print("- Tidak ada peminjaman aktif.")

print(f"\n## 5.c. Daftar Peminjaman {anggota_2.nama} (ID: {anggota_2.id_anggota}) ##")
if anggota_2.daftar_peminjaman:
    for pinjam in anggota_2.daftar_peminjaman:
        detail_buku = perpus.get_buku(pinjam.kode_buku)
        print(f" - {pinjam.info_peminjaman()} (Judul: {detail_buku.judul})")
else:
    print("- Tidak ada peminjaman aktif.")

# 4.e. Pengembalian buku
print("\n### FASE 4: Pengembalian Buku ###")
# Anggota 1 mengembalikan buku A
buku_a_obj = perpus.get_buku("AL001")
anggota_1.kembalikan_buku("AL001", buku_a_obj)

# Cek stok buku A setelah dikembalikan
perpus.info_perpustakaan()