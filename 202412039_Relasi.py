# FILE: relasi_oop.py
# 1. # relasi aggregation

class Nilai:
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor

class Mahasiswa:
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        # 11. # Agregasi: Nilai dapat berdiri sendiri tanpa Mahasiswa
        self.daftar_nilai = [] 

    def tambah_nilai(self, nilai: Nilai):
        self.daftar_nilai.append(nilai)

class MataKuliah:
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama

class ProgramStudi:
    def __init__(self, nama):
        self.nama = nama
        # 24. # Agregasi: MataKuliah dapat berdiri sendiri tanpa ProgramStudi
        self.daftar_matakuliah = [] 

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)

# 29. # relasi composition
class Universitas:
    def __init__(self, nama):
        self.nama = nama
        # Komposisi: ProgramStudi diciptakan dan dikelola sepenuhnya oleh Universitas,
        # tidak dapat eksis tanpa Universitas (meskipun tidak dipaksa di Python)
        self.programs = [] 

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi

# --- Contoh Penggunaan dan Demonstrasi Relasi ---

if __name__ == "__main__":
    # 41. 1. KOMPOSISI: Membuat ProgramStudi (prodi_ti) melalui Universitas (uni)
    uni = Universitas("Universitas A")
    prodi_ti = uni.buat_program("Teknik Informatika")

    # 44. 2. AGREGASI: Membuat MataKuliah (mk) dan menambahkannya ke ProgramStudi (prodi_ti)
    # MataKuliah tetap ada meskipun prodi_ti dihapus (secara konsep)
    mk1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk2 = MataKuliah("TI102", "Struktur Data")
    prodi_ti.tambah_matakuliah(mk1)
    prodi_ti.tambah_matakuliah(mk2)

    # 48. Membuat objek Mahasiswa
    m1 = Mahasiswa("23001", "Budi")
    m2 = Mahasiswa("23002", "Siti")

    # 52. 3. ASOSIASI/AGREGASI: Memberikan Nilai kepada Mahasiswa
    # Nilai dihubungkan (asosiasi) dengan Mahasiswa, dan Nilai di-agregasi oleh Mahasiswa.
    m1.tambah_nilai(Nilai("TI101", 85))
    m1.tambah_nilai(Nilai("TI102", 78))
    m2.tambah_nilai(Nilai("TI101", 90))

    # --- Fungsi untuk Membuat Laporan ---
    def report_program(prodi: ProgramStudi, semua_mahasiswa: list[Mahasiswa]):
        print(f"\n{'*'*40}")
        print(f"Program Studi: {prodi.nama}")
        
        # Daftar Mata Kuliah
        mk_list = [mk.kode for mk in prodi.daftar_matakuliah]
        print(f"MataKuliah: {', '.join(mk_list) or '-'}")
        
        print("Mahasiswa dan rata-rata nilai (MK terkait Prodi):")

        # 62. Mencari Nilai
        for m in semua_mahasiswa:
            # Filter nilai Mahasiswa yang kode MK-nya ada di daftar MK Prodi
            relevan = [
                n for n in m.daftar_nilai 
                if n.kode_mk in mk_list
            ]
            
            # 64. Menghitung rata-rata
            if relevan:
                avg = sum(n.skor for n in relevan) / len(relevan)
                print(f"  {m.nim} - {m.nama}: {round(avg, 2)}")
            else:
                 print(f"  {m.nim} - {m.nama}: (Tidak ada nilai MK relevan)")
        
        print(f"{'-'*40}")

    # 68. Menjalankan laporan
    report_program(prodi_ti, [m1, m2])