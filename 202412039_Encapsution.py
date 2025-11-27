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

if __name__ == "__main__":
    s = Student("S100", "Ahdam", 3.5)
    print(s.name)              # Mengakses atribut publik
    print(s.get_gpa())         # Mengakses GPA melalui metode getter
    s.set_gpa(3.75)            # Mengubah GPA melalui metode setter
    print(s.get_gpa())
    s.add_credits(4)           # Menambah credits melalui metode
    print(s._credits)          # Mengakses atribut protected (secara konvensi)

    # Contoh akses langsung (menunjukkan bahwa ini _sebenarnya_ tidak sepenuhnya private di Python)
    # print(s.__gpa) # Ini akan menghasilkan AttributeError
    # Namun, bisa diakses dengan name mangling:
    # print(s._Student__gpa)