class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        # Daftar untuk menyimpan objek Mahasiswa yang terdaftar
        self.mahasiswa = []

    def tambah_mahasiswa(self, mhs):
        # Menerima objek Mahasiswa dan menambahkannya ke daftar
        if isinstance(mhs, Mahasiswa):
            self.mahasiswa.append(mhs)
        else:
            print("Peringatan: Hanya objek Mahasiswa yang dapat ditambahkan.")
            
    def daftar_mahasiswa(self):
        # Mengembalikan list yang hanya berisi atribut 'nama'
        return [m.nama for m in self.mahasiswa]
    
    # a. Tambahkan method jumlah_mahasiswa()
    def jumlah_mahasiswa(self):
        """Mengembalikan jumlah total mahasiswa yang terdaftar di mata kuliah ini."""
        return len(self.mahasiswa)

class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama

# --- Implementasi Tugas ---

# b. Buat 2 mata kuliah dan 3 mahasiswa
mk1 = MataKuliah("TI201", "Algoritma dan Struktur Data")
mk2 = MataKuliah("TI202", "Pemrograman Web")

m1 = Mahasiswa("23001", "Andi")
m2 = Mahasiswa("23002", "Bima")
m3 = Mahasiswa("23003", "Citra")

# Daftarkan mahasiswa ke masing-masing mata kuliah

# MK 1: Andi, Bima, Citra
mk1.tambah_mahasiswa(m1)
mk1.tambah_mahasiswa(m2)
mk1.tambah_mahasiswa(m3)

# MK 2: Andi, Citra (Bima tidak mengambil MK2)
mk2.tambah_mahasiswa(m1)
mk2.tambah_mahasiswa(m3)

# c. Tampilkan daftar mahasiswa dan jumlah mahasiswanya
print("=" * 50)
print(f"**MATA KULIAH: {mk1.nama} ({mk1.kode})**")
print("-" * 50)
print(f"Daftar Mahasiswa: {', '.join(mk1.daftar_mahasiswa())}")
print(f"Total Mahasiswa: {mk1.jumlah_mahasiswa()}")

print("\n" + "=" * 50)
print(f"**MATA KULIAH: {mk2.nama} ({mk2.kode})**")
print("-" * 50)
print(f"Daftar Mahasiswa: {', '.join(mk2.daftar_mahasiswa())}")
print(f"Total Mahasiswa: {mk2.jumlah_mahasiswa()}")
print("=" * 50)