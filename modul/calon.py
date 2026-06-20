"""
modul/calon.py
Manajemen data calon ketua
"""

import os
from .utils import load_json, save_json


class CalonManager:
    """Kelas untuk mengelola data calon"""
    
    def __init__(self, data_path='data/calon.json'):
        """
        Inisialisasi CalonManager
        
        Args:
            data_path (str): Path file data calon
        """
        self.data_path = data_path
        self.calon = load_json(data_path)
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        """Memastikan direktori data ada"""
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
    
    def save(self):
        """Menyimpan data calon ke file"""
        save_json(self.data_path, self.calon)
    
    def tambah_calon(self, nama, visi):
        """
        Menambah calon baru
        
        Args:
            nama (str): Nama calon
            visi (str): Visi misi calon
        
        Returns:
            dict: Data calon yang ditambahkan
        """
        max_id = 0
        for c in self.calon:
            if c['id'].startswith('CL'):
                num = int(c['id'][2:])
                if num > max_id:
                    max_id = num
        new_id = f"CL{max_id + 1:03d}"
        
        calon_baru = {
            "id": new_id,
            "nama": nama,
            "visi": visi,
            "jumlah_suara": 0
        }
        self.calon.append(calon_baru)
        self.save()
        return calon_baru
    
    def cari_calon(self, id_calon):
        """
        Mencari calon berdasarkan ID
        
        Args:
            id_calon (str): ID calon
        
        Returns:
            dict: Data calon atau None jika tidak ditemukan
        """
        for c in self.calon:
            if c['id'] == id_calon:
                return c
        return None
    
    def get_semua_calon(self):
        """
        Mendapatkan semua calon
        
        Returns:
            list: Daftar semua calon
        """
        return self.calon
    
    def hapus_calon(self, id_calon):
        """
        Menghapus calon berdasarkan ID
        
        Args:
            id_calon (str): ID calon
        
        Returns:
            bool: True jika berhasil, False jika gagal
        """
        calon = self.cari_calon(id_calon)
        if calon:
            self.calon.remove(calon)
            self.save()
            return True
        return False
    
    def reset_suara(self):
        """Reset semua suara calon"""
        for c in self.calon:
            c['jumlah_suara'] = 0
        self.save()
    
    def tampilkan_semua(self, show_visi=False):
        """
        Menampilkan semua calon dalam format tabel
        
        Args:
            show_visi (bool): Menampilkan visi atau tidak
        """
        if not self.calon:
            print("Belum ada data calon.")
            return
        
        print("\n" + "-" * 70)
        if show_visi:
            print(f"{'ID':<10} {'Nama':<20} {'Visi':<30} {'Suara':<10}")
            print("-" * 70)
            for c in self.calon:
                visi_short = c['visi'][:27] + '...' if len(c['visi']) > 30 else c['visi']
                print(f"{c['id']:<10} {c['nama']:<20} {visi_short:<30} {c['jumlah_suara']:<10}")
        else:
            print(f"{'ID':<10} {'Nama':<20} {'Suara':<10}")
            print("-" * 70)
            for c in self.calon:
                print(f"{c['id']:<10} {c['nama']:<20} {c['jumlah_suara']:<10}")
        print("-" * 70)
    
    def get_pemenang(self):
        """
        Mendapatkan calon dengan suara terbanyak
        
        Returns:
            dict: Calon pemenang atau None jika tidak ada
        """
        if not self.calon:
            return None
        return max(self.calon, key=lambda x: x['jumlah_suara'])
    
    def get_total_suara(self):
        """
        Mendapatkan total suara
        
        Returns:
            int: Total suara
        """
        return sum(c['jumlah_suara'] for c in self.calon)