"""
modul/statistik.py
Analisis dan statistik pemilu
"""

from .utils import clear_screen, print_header
from .pemilih import PemilihManager
from .calon import CalonManager


class StatistikAnalisis:
    """Kelas untuk menganalisis statistik pemilu"""
    
    def __init__(self):
        """Inisialisasi StatistikAnalisis"""
        self.pemilih_manager = PemilihManager()
        self.calon_manager = CalonManager()
    
    def tampilkan_statistik(self):
        """Menampilkan statistik lengkap pemilu"""
        clear_screen()
        print_header("STATISTIK PEMILU")
        
        pemilih = self.pemilih_manager.get_semua_pemilih()
        calon = self.calon_manager.get_semua_calon()
        
        total_pemilih = len(pemilih)
        sudah_memilih = len([p for p in pemilih if p['sudah_memilih']])
        belum_memilih = total_pemilih - sudah_memilih
        
        # Statistik dasar
        print("\n📊 STATISTIK PARTISIPASI")
        print("-" * 50)
        print(f"Total Pemilih Terdaftar     : {total_pemilih}")
        print(f"Sudah Memilih               : {sudah_memilih}")
        print(f"Belum Memilih               : {belum_memilih}")
        
        if total_pemilih > 0:
            persentase = (sudah_memilih / total_pemilih) * 100
            print(f"Persentase Partisipasi     : {persentase:.1f}%")
        else:
            print("Persentase Partisipasi     : 0%")
        
        # Statistik calon
        if calon:
            print("\n🏆 STATISTIK CALON")
            print("-" * 50)
            
            total_suara = sum(c['jumlah_suara'] for c in calon)
            
            if total_suara > 0:
                # Calon dengan suara terbanyak
                pemenang = max(calon, key=lambda x: x['jumlah_suara'])
                print(f"Calon dengan Suara Terbanyak : {pemenang['nama']} ({pemenang['jumlah_suara']} suara)")
                
                # Detail per calon
                print("\nDetail Perolehan Suara:")
                calon_urut = sorted(calon, key=lambda x: x['jumlah_suara'], reverse=True)
                for i, c in enumerate(calon_urut, 1):
                    persentase = (c['jumlah_suara'] / total_suara * 100)
                    print(f"  {i}. {c['nama']:<15} : {c['jumlah_suara']} suara ({persentase:.1f}%)")
            else:
                print("Belum ada suara yang masuk.")
        
        print("\n" + "=" * 50)
        input("Tekan Enter untuk kembali...")
    
    def tampilkan_laporan_lengkap(self):
        """Menampilkan laporan lengkap dengan analisis"""
        clear_screen()
        print_header("LAPORAN LENGKAP PEMILU")
        
        pemilih = self.pemilih_manager.get_semua_pemilih()
        calon = self.calon_manager.get_semua_calon()
        
        # 1. Data Pemilih
        print("\n📋 DATA PEMILIH")
        print("-" * 50)
        self.pemilih_manager.tampilkan_semua()
        
        # 2. Data Calon
        print("\n📋 DATA CALON")
        print("-" * 50)
        self.calon_manager.tampilkan_semua(show_visi=True)
        
        # 3. Statistik
        print("\n📊 STATISTIK")
        print("-" * 50)
        
        total_pemilih = len(pemilih)
        sudah_memilih = len([p for p in pemilih if p['sudah_memilih']])
        
        print(f"Total Pemilih      : {total_pemilih}")
        print(f"Sudah Memilih      : {sudah_memilih}")
        
        if total_pemilih > 0:
            print(f"Partisipasi        : {(sudah_memilih/total_pemilih)*100:.1f}%")
        
        total_suara = sum(c['jumlah_suara'] for c in calon)
        print(f"Total Suara        : {total_suara}")
        
        # 4. Analisis
        if calon and total_suara > 0:
            print("\n📈 ANALISIS")
            print("-" * 50)
            
            pemenang = max(calon, key=lambda x: x['jumlah_suara'])
            print(f"🏆 Pemenang        : {pemenang['nama']} ({pemenang['jumlah_suara']} suara)")
            
            # Margin kemenangan
            if len(calon) > 1:
                calon_urut = sorted(calon, key=lambda x: x['jumlah_suara'], reverse=True)
                if calon_urut[0]['jumlah_suara'] > calon_urut[1]['jumlah_suara']:
                    margin = calon_urut[0]['jumlah_suara'] - calon_urut[1]['jumlah_suara']
                    print(f"Margin Kemenangan : {margin} suara")
                else:
                    print("⚠️ Terjadi tie (suara sama)")
        
        print("\n" + "=" * 50)
        input("Tekan Enter untuk kembali...")
    
    def analisis_cepat(self):
        """
        Analisis cepat untuk laporan ringkas
        
        Returns:
            dict: Hasil analisis
        """
        pemilih = self.pemilih_manager.get_semua_pemilih()
        calon = self.calon_manager.get_semua_calon()
        
        total_pemilih = len(pemilih)
        sudah_memilih = len([p for p in pemilih if p['sudah_memilih']])
        total_suara = sum(c['jumlah_suara'] for c in calon)
        
        hasil = {
            'total_pemilih': total_pemilih,
            'sudah_memilih': sudah_memilih,
            'belum_memilih': total_pemilih - sudah_memilih,
            'partisipasi': (sudah_memilih / total_pemilih * 100) if total_pemilih > 0 else 0,
            'total_suara': total_suara
        }
        
        if calon and total_suara > 0:
            pemenang = max(calon, key=lambda x: x['jumlah_suara'])
            hasil['pemenang'] = {
                'nama': pemenang['nama'],
                'suara': pemenang['jumlah_suara']
            }
            
            if len(calon) > 1:
                calon_urut = sorted(calon, key=lambda x: x['jumlah_suara'], reverse=True)
                if calon_urut[0]['jumlah_suara'] > calon_urut[1]['jumlah_suara']:
                    hasil['margin'] = calon_urut[0]['jumlah_suara'] - calon_urut[1]['jumlah_suara']
                else:
                    hasil['margin'] = 0
                    hasil['tie'] = True
        
        return hasil