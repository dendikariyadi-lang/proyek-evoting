"""
main.py
Program utama sistem e-voting pemilihan ketua organisasi mahasiswa
"""

from modul.utils import clear_screen, print_header, print_menu, get_input
from modul.pemilih import PemilihManager
from modul.calon import CalonManager
from modul.voting import VotingSystem
from modul.statistik import StatistikAnalisis

def menu_utama():
    """
    Menu utama aplikasi
    """
    pemilih_manager = PemilihManager()
    calon_manager = CalonManager()
    voting_system = VotingSystem()
    statistik = StatistikAnalisis()
    
    while True:
        clear_screen()
        print_header("SISTEM E-VOTING PEMILIHAN KETUA ORGANISASI")
        print("\nSelamat datang di sistem e-voting!")
        
        print_menu({
            '1': 'Manajemen Pemilih',
            '2': 'Manajemen Calon',
            '3': 'Proses Voting',
            '4': 'Hasil Sementara',
            '5': 'Statistik & Analisis',
            '6': 'Reset Data',
            '0': 'Keluar'
        })
        
        pilihan = get_input("Pilih menu: ", 
                           lambda x: x in ['0','1','2','3','4','5','6'],
                           "Pilihan tidak valid!")
        
        if pilihan == '0':
            clear_screen()
            print("Terima kasih telah menggunakan sistem e-voting!")
            break
        
        elif pilihan == '1':
            menu_manajemen_pemilih(pemilih_manager)
        
        elif pilihan == '2':
            menu_manajemen_calon(calon_manager)
        
        elif pilihan == '3':
            voting_system.vote()
        
        elif pilihan == '4':
            voting_system.tampilkan_hasil_sementara()
        
        elif pilihan == '5':
            menu_statistik(statistik)
        
        elif pilihan == '6':
            menu_reset_data(pemilih_manager, calon_manager)

def menu_manajemen_pemilih(manager):
    """
    Menu manajemen pemilih
    Args:
        manager (PemilihManager): Instance manager pemilih
    """
    while True:
        clear_screen()
        print_header("MANAJEMEN PEMILIH")
        
        print_menu({
            '1': 'Tambah Pemilih',
            '2': 'Lihat Semua Pemilih',
            '3': 'Cari Pemilih',
            '4': 'Hapus Pemilih',
            '5': 'Lihat yang Belum Memilih',
            '6': 'Lihat yang Sudah Memilih',
            '0': 'Kembali'
        })
        
        pilihan = get_input("Pilih menu: ",
                           lambda x: x in ['0','1','2','3','4','5','6'],
                           "Pilihan tidak valid!")
        
        if pilihan == '0':
            break
        
        elif pilihan == '1':
            clear_screen()
            print_header("TAMBAH PEMILIH")
            nama = input("Nama: ").strip()
            jurusan = input("Jurusan: ").strip()
            if nama and jurusan:
                pemilih = manager.tambah_pemilih(nama, jurusan)
                print(f"\n✅ Pemilih berhasil ditambahkan! ID: {pemilih['id']}")
            else:
                print("Nama dan jurusan harus diisi!")
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '2':
            clear_screen()
            print_header("DAFTAR PEMILIH")
            manager.tampilkan_semua()
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '3':
            clear_screen()
            print_header("CARI PEMILIH")
            id_pemilih = input("Masukkan ID Pemilih: ").strip()
            pemilih = manager.cari_pemilih(id_pemilih)
            if pemilih:
                print(f"\nID: {pemilih['id']}")
                print(f"Nama: {pemilih['nama']}")
                print(f"Jurusan: {pemilih['jurusan']}")
                print(f"Status: {'Sudah Memilih' if pemilih['sudah_memilih'] else 'Belum Memilih'}")
            else:
                print("Pemilih tidak ditemukan!")
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '4':
            clear_screen()
            print_header("HAPUS PEMILIH")
            manager.tampilkan_semua()
            id_pemilih = input("\nMasukkan ID Pemilih yang akan dihapus: ").strip()
            if manager.hapus_pemilih(id_pemilih):
                print("✅ Pemilih berhasil dihapus!")
            else:
                print("Pemilih tidak ditemukan!")
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '5':
            clear_screen()
            print_header("PEMILIH BELUM MEMILIH")
            pemilih = manager.get_belum_memilih()
            if pemilih:
                print("\n" + "-" * 60)
                print(f"{'ID':<10} {'Nama':<20} {'Jurusan':<20}")
                print("-" * 60)
                for p in pemilih:
                    print(f"{p['id']:<10} {p['nama']:<20} {p['jurusan']:<20}")
                print("-" * 60)
            else:
                print("Semua pemilih sudah memilih!")
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '6':
            clear_screen()
            print_header("PEMILIH SUDAH MEMILIH")
            pemilih = manager.get_sudah_memilih()
            if pemilih:
                print("\n" + "-" * 60)
                print(f"{'ID':<10} {'Nama':<20} {'Jurusan':<20}")
                print("-" * 60)
                for p in pemilih:
                    print(f"{p['id']:<10} {p['nama']:<20} {p['jurusan']:<20}")
                print("-" * 60)
            else:
                print("Belum ada pemilih yang memilih!")
            input("\nTekan Enter untuk kembali...")

def menu_manajemen_calon(manager):
    """
    Menu manajemen calon
    Args:
        manager (CalonManager): Instance manager calon
    """
    while True:
        clear_screen()
        print_header("MANAJEMEN CALON")
        
        print_menu({
            '1': 'Tambah Calon',
            '2': 'Lihat Semua Calon',
            '3': 'Cari Calon',
            '4': 'Hapus Calon',
            '0': 'Kembali'
        })
        
        pilihan = get_input("Pilih menu: ",
                           lambda x: x in ['0','1','2','3','4'],
                           "Pilihan tidak valid!")
        
        if pilihan == '0':
            break
        
        elif pilihan == '1':
            clear_screen()
            print_header("TAMBAH CALON")
            nama = input("Nama Calon: ").strip()
            visi = input("Visi Misi: ").strip()
            if nama and visi:
                calon = manager.tambah_calon(nama, visi)
                print(f"\n✅ Calon berhasil ditambahkan! ID: {calon['id']}")
            else:
                print("Nama dan visi harus diisi!")
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '2':
            clear_screen()
            print_header("DAFTAR CALON")
            manager.tampilkan_semua(show_visi=True)
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '3':
            clear_screen()
            print_header("CARI CALON")
            id_calon = input("Masukkan ID Calon: ").strip()
            calon = manager.cari_calon(id_calon)
            if calon:
                print(f"\nID: {calon['id']}")
                print(f"Nama: {calon['nama']}")
                print(f"Visi: {calon['visi']}")
                print(f"Jumlah Suara: {calon['jumlah_suara']}")
            else:
                print("Calon tidak ditemukan!")
            input("\nTekan Enter untuk kembali...")
        
        elif pilihan == '4':
            clear_screen()
            print_header("HAPUS CALON")
            manager.tampilkan_semua()
            id_calon = input("\nMasukkan ID Calon yang akan dihapus: ").strip()
            if manager.hapus_calon(id_calon):
                print("✅ Calon berhasil dihapus!")
            else:
                print("Calon tidak ditemukan!")
            input("\nTekan Enter untuk kembali...")

def menu_statistik(statistik):
    """
    Menu statistik
    Args:
        statistik (StatistikAnalisis): Instance statistik
    """
    while True:
        clear_screen()
        print_header("STATISTIK & ANALISIS")
        
        print_menu({
            '1': 'Statistik Partisipasi',
            '2': 'Laporan Lengkap',
            '0': 'Kembali'
        })
        
        pilihan = get_input("Pilih menu: ",
                           lambda x: x in ['0','1','2'],
                           "Pilihan tidak valid!")
        
        if pilihan == '0':
            break
        elif pilihan == '1':
            statistik.tampilkan_statistik()
        elif pilihan == '2':
            statistik.tampilkan_laporan_lengkap()

def menu_reset_data(pemilih_manager, calon_manager):
    """
    Menu reset data
    Args:
        pemilih_manager (PemilihManager): Instance manager pemilih
        calon_manager (CalonManager): Instance manager calon
    """
    clear_screen()
    print_header("RESET DATA")
    
    print("⚠️ PERINGATAN: Tindakan ini akan mereset data!")
    print_menu({
        '1': 'Reset Suara Calon',
        '2': 'Reset Status Pemilih',
        '3': 'Reset Semua Data',
        '0': 'Kembali'
    })
    
    pilihan = get_input("Pilih menu: ",
                       lambda x: x in ['0','1','2','3'],
                       "Pilihan tidak valid!")
    
    if pilihan == '1':
        konfirmasi = input("Reset semua suara calon? (y/n): ").lower()
        if konfirmasi == 'y':
            calon_manager.reset_suara()
            print("✅ Suara calon berhasil direset!")
        else:
            print("Dibatalkan.")
    
    elif pilihan == '2':
        konfirmasi = input("Reset status semua pemilih? (y/n): ").lower()
        if konfirmasi == 'y':
            pemilih_manager.reset_voting()
            print("✅ Status pemilih berhasil direset!")
        else:
            print("Dibatalkan.")
    
    elif pilihan == '3':
        konfirmasi = input("Reset SEMUA data? (y/n): ").lower()
        if konfirmasi == 'y':
            pemilih_manager.pemilih = []
            calon_manager.calon = []
            pemilih_manager.save()
            calon_manager.save()
            print("✅ Semua data berhasil direset!")
        else:
            print("Dibatalkan.")
    
    input("\nTekan Enter untuk kembali...")

def main():
    """
    Fungsi utama program
    """
    try:
        menu_utama()
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan oleh pengguna.")
    except Exception as e:
        print(f"\n❌ Terjadi kesalahan: {e}")

if __name__ == "__main__":
    main()