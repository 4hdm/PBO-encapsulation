class Mahasiswa:
    def __init__(self, nim, nama, semester=1, ipk=0.0):
        # a. Atribut Public
        self.nim = nim      # public (dapat diakses/diubah langsung)
        self.nama = nama    # public (dapat diakses/diubah langsung)
        
        # a. Atribut Protected dan Private
        self._semester = semester  # protected (konvensi: satu underscore)
        self.__ipk = ipk           # private (konvensi: dua underscore)

    # --- Getter dan Setter untuk Atribut Protected (_semester) ---
    def get_semester(self):
        """Getter: Mengembalikan nilai semester."""
        return self._semester

    def set_semester(self, nilai_baru):
        """Setter: Mengubah nilai semester (dengan validasi opsional)."""
        if nilai_baru < 1:
            raise ValueError("Semester harus minimal 1.")
        self._semester = nilai_baru

    # --- Getter dan Setter untuk Atribut Private (__ipk) ---
    def get_ipk(self):
        """Getter: Mengembalikan nilai IPK."""
        return self.__ipk

    def set_ipk(self, nilai_baru):
        """Setter: Mengubah nilai IPK (dengan validasi rentang 0.0 - 4.0)."""
        if not (0.0 <= nilai_baru <= 4.0):
            raise ValueError("IPK harus antara 0.0 dan 4.0.")
        self.__ipk = round(nilai_baru, 2)


if __name__ == "__main__":
    mhs1 = Mahasiswa("23001", "Rani", semester=3, ipk=3.65)
    mhs2 = Mahasiswa("23002", "Dedi", semester=1, ipk=2.88)

    print("=" * 50)
    print("KONDISI AWAL MAHASISWA")
    print("-" * 50)
    
    # Tampilkan: nim dan nama (Akses Langsung), semester dan IPK (Akses melalui Getter)
    print(f"1. {mhs1.nama} (NIM: {mhs1.nim})")
    print(f"   Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}")
    print(f"2. {mhs2.nama} (NIM: {mhs2.nim})")
    print(f"   Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}")

    # c. Ganti semester dan IPK (bebas ingin mengganti dengan angka berapapun)
    print("\n" + "=" * 50)
    print("PROSES PENGGANTIAN NILAI (MENGGUNAKAN SETTER)")
    print("-" * 50)
    
    # Ganti semester mhs1 dari 3 menjadi 4
    mhs1.set_semester(4)
    print(f"{mhs1.nama} naik ke semester 4.")
    
    # Ganti IPK mhs2 dari 2.88 menjadi 3.70
    mhs2.set_ipk(3.70)
    print(f"IPK {mhs2.nama} diubah menjadi 3.70.")
    
    # Demonstrasi Enkapsulasi: Mencoba mengatur IPK yang invalid
    try:
        mhs1.set_ipk(5.0)
    except ValueError as e:
        print(f" Gagal update IPK: {e}")

    print("\n" + "=" * 50)
    print("KONDISI AKHIR MAHASISWA")
    print("-" * 50)
    print(f"1. {mhs1.nama} (NIM: {mhs1.nim})")
    print(f"   Semester: {mhs1.get_semester()} | IPK: {mhs1.get_ipk()}") # IPK tetap 3.65
    print(f"2. {mhs2.nama} (NIM: {mhs2.nim})")
    print(f"   Semester: {mhs2.get_semester()} | IPK: {mhs2.get_ipk()}") # IPK diubah menjadi 3.7
    print("=" * 50)