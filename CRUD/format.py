class Siswa:
    def __init__(self, nama, kelas, nisn, tanggal_lahir, status):
        self.nama = nama
        self.kelas = kelas
        self.nisn = nisn
        self.tanggal_lahir = tanggal_lahir
        self.status = status

    def create(self):
        baris = f"{self.nama},{self.kelas},{self.nisn},{self.tanggal_lahir},{self.status}\n"
        with open("database.txt", "a", encoding = "UTF-8") as file:
            file.write(baris)
            print("BERHASIL✅")

        Siswa.read()

    def read():
        print("="*37, "DAFTAT SISWA", "="*36)
        print(f"{"No":^4}|{"Nama":^25}|{"Kelas":^5}|{"NISN":^12}|{"Tanggal Lahir":^20}|{"Status":^15}|")
        with open("database.txt", "r") as file:
            for index, data in enumerate(file, start= 1):
                data = data.strip().split(",")
                print(f"{index:^4}|{data[0]:^25}|{data[1]:^5}|{data[2]:^12}|{data[3]:^20}|{data[4]:^15}|")





        
