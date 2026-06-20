# Sistem E-Voting Pemilihan Ketua Organisasi Mahasiswa

## Deskripsi
Sistem simulasi pemilu elektronik (e-voting) untuk memilih ketua organisasi mahasiswa. Dibangun dengan Python dan menggunakan penyimpanan data JSON.

## Fitur
1. **Manajemen Pemilih**
   - Tambah, lihat, cari, dan hapus pemilih
   - Status voting (sudah/belum memilih)
   - ID unik otomatis (format: PMxxx)
   - Validasi data pemilih

2. **Manajemen Calon**
   - Tambah, lihat, cari, dan hapus calon
   - Visi misi masing-masing calon
   - ID unik otomatis (format: CLxxx)
   - Perolehan suara otomatis

3. **Proses Voting**
   - Validasi ID pemilih (harus terdaftar)
   - Validasi status pemilih (belum memilih)
   - Validasi ID calon (harus terdaftar)
   - Konfirmasi sebelum voting
   - Update otomatis suara dan status pemilih

4. **Hasil Sementara**
   - Tampilan peringkat suara
   - Persentase perolehan suara
   - Pemenang sementara

5. **Statistik & Analisis**
   - Total pemilih terdaftar
   - Jumlah sudah/belum memilih
   - Persentase partisipasi
   - Calon dengan suara terbanyak
   - Margin kemenangan
   - Laporan lengkap

6. **Reset Data**
   - Reset suara calon
   - Reset status pemilih
   - Reset semua data

## Struktur Proyek