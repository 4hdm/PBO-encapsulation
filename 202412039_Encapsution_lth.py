class Student:
    def __init__(self, sid, name, gpa=0.0):
        self.sid = sid          # public
        self.name = name        # public
        self._credits = 0       # protected
        self.__gpa = gpa        # private

    def get_gpa(self):
        return self.__gpa

    def set_gpa(self, value):
        if not (0.0 <= value <= 4.0):
            raise ValueError("GPA harus antara 0.0 dan 4.0")
        self.__gpa = round(value, 2)

    def add_credits(self, n):
        if n < 0:
            raise ValueError("credits tidak boleh negatif")
        self._credits += n
        
    # --- Metode Baru: classify() ---
    def classify(self):
        """Mengembalikan klasifikasi akademik berdasarkan GPA."""
        gpa = self.get_gpa() # Menggunakan getter untuk mendapatkan nilai GPA yang terenkapsulasi
        
        if gpa >= 3.5:
            return "Cum Laude"
        elif gpa >= 2.5: # Secara implisit berarti 2.5 <= gpa < 3.5
            return "Good"
        else: # GPA < 2.5
            return "Remedial"

# --- Contoh Penggunaan ---
if __name__ == "__main__":
    s1 = Student("S100", "Ahdam", 3.95)
    s2 = Student("S101", "repi", 1.90)
    s3 = Student("S102", "jack", 2.5)
    
    print(f"Mahasiswa {s1.name} (GPA {s1.get_gpa()}): {s1.classify()}")
    print(f"Mahasiswa {s2.name} (GPA {s2.get_gpa()}): {s2.classify()}")
    print(f"Mahasiswa {s3.name} (GPA {s3.get_gpa()}): {s3.classify()}")
    
    # Mengubah GPA Budi menjadi lebih rendah
    s2.set_gpa(2.4)
    print(f"\nSetelah update: Mahasiswa {s2.name} (GPA {s2.get_gpa()}): {s2.classify()}")