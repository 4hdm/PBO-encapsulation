# FILE: relasi_oop_lengkap.py

class Nilai:
    """Merepresentasikan nilai mata kuliah tunggal."""
    def __init__(self, kode_mk: str, skor: float):
        self.kode_mk = kode_mk
        self.skor = skor

class Mahasiswa:
    """Merepresentasikan objek Mahasiswa dengan daftar nilai."""
    def __init__(self, nim, nama):
        self.nim = nim
        self.nama = nama
        self.daftar_nilai = [] # Relasi Agregasi dengan Nilai

    def tambah_nilai(self, nilai: Nilai):
        """Menambahkan objek Nilai ke daftar Mahasiswa."""
        self.daftar_nilai.append(nilai)

    # f. Tambahkan method rata_rata() pada class Mahasiswa
    def rata_rata(self):
        """Menghitung rata-rata skor dari semua Nilai yang dimiliki mahasiswa."""
        if not self.daftar_nilai:
            return 0.0
        
        total_skor = sum(n.skor for n in self.daftar_nilai)
        return total_skor / len(self.daftar_nilai)

class MataKuliah:
    """Merepresentasikan objek Mata Kuliah."""
    def __init__(self, kode: str, nama: str):
        self.kode = kode
        self.nama = nama

class ProgramStudi:
    """Merepresentasikan Program Studi yang memiliki daftar Mata Kuliah."""
    def __init__(self, nama):
        self.nama = nama
        self.daftar_matakuliah = [] # Relasi Agregasi dengan MataKuliah

    def tambah_matakuliah(self, mk: MataKuliah):
        self.daftar_matakuliah.append(mk)

    # d. Tampilkan daftar mata kuliah
    def tampilkan_mk(self):
        """Mengembalikan string daftar kode mata kuliah."""
        return [mk.kode for mk in self.daftar_matakuliah]

class Universitas:
    """Merepresentasikan Universitas yang menampung Program Studi (Komposisi)."""
    def __init__(self, nama):
        self.nama = nama
        self.programs = [] # Relasi Komposisi dengan ProgramStudi

    def buat_program(self, nama_prodi):
        prodi = ProgramStudi(nama_prodi)
        self.programs.append(prodi)
        return prodi

# --- Fungsi Laporan (Digunakan untuk tugas g) ---
def report_program(prodi: ProgramStudi, semua_mahasiswa: list[Mahasiswa]):
    """Membuat laporan rata-rata mahasiswa hanya untuk MK yang relevan dengan Prodi."""
    print(f"\n{'='*60}")
    print(f"LAPORAN PROGRAM STUDI: {prodi.nama.upper()}")
    print(f"{'='*60}")
    
    mk_list_kode = prodi.tampilkan_mk()
    print(f"Daftar Mata Kuliah Prodi: {', '.join(mk_list_kode)}")
    
    print("\nRata-rata Nilai Mahasiswa (Hanya MK Relevan):")
    
    for m in semua_mahasiswa:
        # Filter nilai Mahasiswa yang kode MK-nya ada di daftar MK Prodi
        relevan = [
            n for n in m.daftar_nilai 
            if n.kode_mk in mk_list_kode
        ]
        
        if relevan:
            avg = sum(n.skor for n in relevan) / len(relevan)
            print(f"  {m.nim} - {m.nama}: {round(avg, 2)}")
        else:
             print(f"  {m.nim} - {m.nama}: (Tidak ada nilai MK relevan)")
    
    print(f"{'-'*60}")
    

if __name__ == "__main__":
    # Inisialisasi Universitas dan Prodi awal (dari contoh sebelumnya)
    uni = Universitas("Universitas A")
    prodi_ti = uni.buat_program("Teknik Informatika")

    # a. Tambahkan 2 Program Studi baru
    prodi_SI = uni.buat_program("Sistem Informasi")
    prodi_BD = uni.buat_program("Bisnis DIgital")
    
    # b. Tambahkan minimal 2 Mata Kuliah di masing-masing Prodi
    # TEKNIK INFORMATIKA (TI)
    mk_ti1 = MataKuliah("TI101", "Pemrograman Dasar")
    mk_ti2 = MataKuliah("TI102", "Struktur Data")
    prodi_ti.tambah_matakuliah(mk_ti1)
    prodi_ti.tambah_matakuliah(mk_ti2)

    # SISTEM INFORMASI (SI)
    mk_si1 = MataKuliah("SI201", "Kalkulus")
    mk_si2 = MataKuliah("SI202", "matematika diskrit")
    prodi_SI.tambah_matakuliah(mk_si1)
    prodi_SI.tambah_matakuliah(mk_si2)

    # BISNIS DIGITAL (BD)
    mk_bd1 = MataKuliah("BD301", "Digital Marketing")
    mk_bd2 = MataKuliah("BD302", "Matematika diskrit")
    prodi_BD.tambah_matakuliah(mk_bd1)
    prodi_BD.tambah_matakuliah(mk_bd2)

    # c. Buat 3 Mahasiswa dan tambahkan Nilai
    m1 = Mahasiswa("2024012", "ahdam")   
    m2 = Mahasiswa("2024013", "aisyah")  
    m3 = Mahasiswa("2024014", "hesty")   
    
    semua_mahasiswa = [m1, m2, m3]

    # Nilai Budi (TI dan MN)
    m1.tambah_nilai(Nilai("TI101", 100))
    m1.tambah_nilai(Nilai("BD301", 95))
    m1.tambah_nilai(Nilai("TI102", 100))
    
    # Nilai Siti (AK dan MN)
    m2.tambah_nilai(Nilai("SI201", 90))
    m2.tambah_nilai(Nilai("BD301", 80))
    
    # Nilai Ahmad (TI dan AK)
    m3.tambah_nilai(Nilai("TI101", 88))
    m3.tambah_nilai(Nilai("SI202", 82))
    
    # d. Tampilkan daftar mata kuliah dari setiap Program Studi
    print("\n\n*** Daftar Mata Kuliah per Program Studi ***")
    for prodi in uni.programs:
        print(f"  {prodi.nama.upper()}: {', '.join(prodi.tampilkan_mk())}")

    # e. Tampilkan daftar nilai untuk setiap mahasiswa
    print("\n*** Daftar Nilai Setiap Mahasiswa ***")
    for m in semua_mahasiswa:
        nilai_str = ", ".join([f"{n.kode_mk}: {n.skor}" for n in m.daftar_nilai])
        print(f"  {m.nama} ({m.nim}): {nilai_str}")

    # f. Tampilkan rata-rata nilai setiap mahasiswa
    print("\n*** Rata-rata Nilai Setiap Mahasiswa (SEMUA MK) ***")
    for m in semua_mahasiswa:
        print(f"  {m.nama}: {round(m.rata_rata(), 2)}")
        
    # g. Panggil fungsi report_program untuk setiap Program Studi
    
    # Laporan Prodi Teknik Informatika (TI)
    report_program(prodi_ti, semua_mahasiswa)

    # Laporan Prodi Sistem Informasi (SI)
    report_program(prodi_SI, semua_mahasiswa)
    
    # Laporan Prodi Bisnis Digital (BD)
    report_program(prodi_BD, semua_mahasiswa)