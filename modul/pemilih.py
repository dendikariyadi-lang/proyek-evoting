"""
modul/pemilih.py
Manajemen data pemilih
"""

import os
from .utils import load_json, save_json


class PemilihManager:
    """Kelas untuk mengelola data pemilih"""
    
    def __init__(self, data_path='data/pemilih.json'):
        """
        Inisialisasi PemilihManager
        
        Args:
            data_path (str): Path file data pemilih
        """
        self.data_path = data_path
        self.pemilih = load_json(data_path)
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        """Memastikan direktori data ada"""
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
    
    def save(self):
        """Menyimpan data pemilih ke file"""
        save_json(self.data_path, self.pemilih)
    
    def tambah_pemilih(self, nama, jurusan):
        """
        Menambah pemilih baru
        
        Args:
            nama (str): Nama pemilih
            jurusan (str): Jurusan pemilih
        
        Returns:
            dict: Data pemilih yang ditambahkan
        """
        # Generate ID otomatis
        max_id = 0
        for p in self.pemilih:
            if p['id'].startswith('PM'):
                num = int(p['id'][2:])
                if num > max_id:
                    max_id = num
        new_id = f"PM{max_id + 1:03d}"
        
        pemilih_baru = {
            "id": new_id,
            "nama": nama,
            "jurusan": jurusan,
            "sudah_memilih": False
        }
        self.pemilih.append(pemilih_baru)
        self.save()
        return pemilih_baru
    
    def cari_pemilih(self, id_pemilih):
        """
        Mencari pemilih berdasarkan ID
        
        Args:
            id_pemilih (str): ID pemilih
        
        Returns:
            dict: Data pemilih atau None jika tidak ditemukan
        """
        for p in self.pemilih:
            if p['id'] == id_pemilih:
                return p
        return None
    
    def get_semua_pemilih(self):
        """
        Mendapatkan semua pemilih
        
        Returns:
            list: Daftar semua pemilih
        """
        return self.pemilih
    
    def get_belum_memilih(self):
        """
        Mendapatkan pemilih yang belum memilih
        
        Returns:
            list: Daftar pemilih yang belum memilih
        """
        return [p for p in self.pemilih if not p['sudah_memilih']]
    
    def get_sudah_memilih(self):
        """
        Mendapatkan pemilih yang sudah memilih
        
        Returns:
            list: Daftar pemilih yang sudah memilih
        """
        return [p for p in self.pemilih if p['sudah_memilih']]
    
    def hapus_pemilih(self, id_pemilih):
        """
        Menghapus pemilih berdasarkan ID
        
        Args:
            id_pemilih (str): ID pemilih
        
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        pemilih = self.cari_pemilih(id_pemilih)
        if pemilih:
            self.pemilih.remove(pemilih)
            self.save()
            return True
        return False
    
    def reset_voting(self):
        """Reset status voting semua pemilih"""
        for p in self.pemilih:
            p['sudah_memilih'] = False
        self.save()
    
    def tampilkan_semua(self):
        """Menampilkan semua pemilih dalam format tabel"""
        if not self.pemilih:
            print("Belum ada data pemilih.")
            return
        
        print("\n" + "-" * 70)
        print(f"{'ID':<10} {'Nama':<20} {'Jurusan':<20} {'Status':<15}")
        print("-" * 70)
        for p in self.pemilih:
            status = "Sudah Memilih" if p['sudah_memilih'] else "Belum Memilih"
            print(f"{p['id']:<10} {p['nama']:<20} {p['jurusan']:<20} {status:<15}")
        print("-" * 70)
    
    def get_total_pemilih(self):
        """
        Mendapatkan total pemilih
        
        Returns:
            int: Jumlah total pemilih
        """
        return len(self.pemilih)