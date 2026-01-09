class Mahasiswa:
    def __init__(self, nim, nama, jurusan, ipk):
        self.nim = nim
        self.nama = nama
        self.jurusan = jurusan
        self.ipk = ipk
        
    def to_dict(self):
        return {
            'NIM' : self.nim,
            'Nama' : self.nama,
            'Jurusan' : self.jurusan,
            'IPK': self.ipk
        }
        
class View:
    @staticmethod
    def tampilkan_menu():
        print("\n" + "="*50)
        print("SISTEM MANAJEMEN DATA MAHASISWA")
        print("=" *50)
        print("1. Tambah Data Mahasiswa")
        print("2. Tampilkan Semua Data")
        print("3. Cari Data Mahasiswa")
        print("4. Keluar")
        print("=" *50)
    
    @staticmethod    
    def tampilkan_data(data_mahasiswa):
        if not data_mahasiswa:
            print("Belum ada data mahasiswa")
            return
        
        print("\n" + "="*82)
        print(f"| {'No':^4} | {'NIM':^15} | {'Nama':^20} | {'Jurusan':^20} | {'IPK':^7} |")
        print("=" *82)
        
        count = 0
        for mhs in data_mahasiswa:
            data = mhs.to_dict()
            count = count +1
            print(f"| {count:^4} | {data['NIM']:<15} | {data['Nama']:<20} | {data['Jurusan']:<20} | {data['IPK']:^7} |")
        print("=" *82)
    
    @staticmethod    
    def tampilkan_pesan(pesan, tipe="info"):
        prefix = {
            "info": "[INFO]",
            "error": "[ERROR]",
            "sukses": "[SUKSES]"
        }
        print(f"\n{prefix.get(tipe, '[INFO]')} {pesan}")
        
class Process:
    def __init__(self):
        self.data_mahasiswa = []
        
    def tambah_mahasiswa(self, nim, nama, jurusan, ipk):
        try:
            if any(mhs.nim == nim for mhs in self.data_mahasiswa):
                raise ValueError("NIM sudah terdaftar!")
            
            mahasiswa = Mahasiswa(nim, nama, jurusan, float(ipk))
            self.data_mahasiswa.append(mahasiswa)
            return True, "Data mahasiswa berhasil ditambahkan!"
        except Exception as e:
            return False, str(e)
        
    def cari_mahasiswa(self, nim):
        hasil = [mhs for mhs in self.data_mahasiswa if mhs.nim == nim]
        return hasil
    
    def get_semua_data(self):
        return self.data_mahasiswa
    
    
class Validator:
    @staticmethod
    def validasi_nim(nim):
        if not nim:
            raise ValueError("NIM tidak boleh kosong!")
        return nim
    
    @staticmethod
    def validasi_nama(nama):
        if not nama:
            raise ValueError("Nama tidak boleh kosong!")
        return nama
    
    @staticmethod
    def validasi_jurusan(jurusan):
        if not jurusan:
            raise ValueError("Jurusan tidak boleh kosong!")
        return jurusan
    
    @staticmethod
    def validasi_ipk(ipk):
        try:
            ipk_float = float(ipk)
            if ipk_float < 0.0 or ipk_float > 4.0:
                raise ValueError("IPK harus antara 0.0 - 4.0!")
            return ipk_float
        except ValueError:
            raise ValueError("IPK harus berupa angka yang valid!")
        
def main():
    process = Process()
    view = View()
    validator = Validator()
    
    while True:
        view.tampilkan_menu()
        pilihan = input("Pilih menu 1 - 4:")
        
        if pilihan == "1" :
            print("\n--- Tambah Data Mahasiswa ---")
            try:
                nim = input("Masukan NIM:").strip()
                nim = validator.validasi_nim(nim)
                
                nama = input("Masukan Nama:").strip()
                nama = validator.validasi_nama(nama)
                
                jurusan = input("Masukan Jurusan:").strip()
                jurusan = validator.validasi_jurusan(jurusan)
                
                ipk = input("Masukan IPK:").strip()
                ipk = validator.validasi_ipk(ipk)
            
                sukses, pesan = process.tambah_mahasiswa(nim, nama, jurusan, ipk)
                if sukses:
                    view.tampilkan_pesan(pesan, "sukses")
                else:
                    view.tampilkan_pesan(pesan, "error")
                
            except ValueError as e:
                view.tampilkan_pesan(str(e), "error")
            except Exception as e:
                view.tampilkan_pesan(f"Terjadi kesalahan: {str(e)}", "error")
            
                
        elif pilihan == "2":
            data = process.get_semua_data()
            view.tampilkan_data(data)
            
        elif pilihan == "3":
            nim = input("Masukan NIM yang dicari:")
            hasil = process.cari_mahasiswa(nim)
            if hasil:
                view.tampilkan_data(hasil)
            else:
                view.tampilkan_pesan(f"Data mahasiswa denga NIM {nim} tidak ditemukan!", "info")
                
        elif pilihan == "4":
            view.tampilkan_pesan("Terima kasih telah menggunakan program ini!", "info")
            break
        
        else:
            print("Pilihan tidak valid, silakan pilih 1 - 4!", "error")
            
            
if __name__ == "__main__":
    main()