class MataKuliah:
    def __init__(self, kode, nama):
        self.kode = kode
        self.nama = nama
        self.mahasiswa = []  # Daftar objek Mahasiswa

    def tambah_mahasiswa(self, mhs):
        # Menerima objek Mahasiswa dan menambahkannya ke daftar
        self.mahasiswa.append(mhs)

    def daftar_mahasiswa(self):
        # Mengembalikan list yang hanya berisi atribut 'nama' dari setiap objek Mahasiswa
        return [m.nama for m in self.mahasiswa]

class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama

# Contoh penggunaan
mk = MataKuliah("TI101", "Pemrograman Dasar")
m1 = Mahasiswa("23001", "Budi")
m2 = Mahasiswa("23002", "Siti")

# Menambahkan objek Mahasiswa ke objek MataKuliah
mk.tambah_mahasiswa(m1)
mk.tambah_mahasiswa(m2)

# Mencetak daftar nama mahasiswa yang terdaftar di mata kuliah
print(mk.daftar_mahasiswa())
# Output: ['Budi', 'Siti']