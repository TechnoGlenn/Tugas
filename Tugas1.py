import os
from CRUD.format import Siswa

def awal():
    if __name__ == "__main__":
        os.system("cls")
        print("Sistem Manajemen Siswa")

        print("""Pilih Menu:
            [1] Tambah Siswa
            [2] Hapus Siswa
            [3] Daftar Siswa
            [4] Edit Siswa""")

awal()

while True:
    pilihan = input("Pilih menu(1-4)= ")
    match pilihan:
        case "1": 
            nama = input("Masukkan Nama Siswa= ")
            kelas = input("Masukkan Kelas Siswa= ")
            nisn = input("NISN= ")
            tanggal_lahir = input("Masukkan tanggal lahir siswa= ")
            status = input("Masukkan Status Siswa= ")

            data_siswa = Siswa(nama, kelas, nisn, tanggal_lahir, status)
            
            Siswa.create(data_siswa)

        case "2": print("Hapus")
        case "3": Siswa.read()
        case "4": print("Edit")
        case _: print("Pilihan hanya 1-4!")

    while True:
        selesai = input("Apakah sudah selesai?(y/n)")
        if selesai == "y" or selesai == "Y":
            print("Done!")
            break
        elif selesai == "n" or selesai == "N":
            break
        else:
            print("pilihan hanya yes(y) atau no(n)")
    
    if selesai == "y" or selesai == "Y":
        break
    
    else:
        awal()


