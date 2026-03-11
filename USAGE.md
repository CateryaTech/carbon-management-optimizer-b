# 📖 Panduan Penggunaan Conservation Area Carbon Management Optimizer

## Daftar Isi

1. [Memulai](#memulai)
2. [Kalkulator Karbon](#kalkulator-karbon)
3. [Peta Geospasial](#peta-geospasial)
4. [Optimasi](#optimasi)
5. [Simulasi Skenario](#simulasi-skenario)
6. [Benchmark](#benchmark)
7. [Export Data](#export-data)
8. [FAQ](#faq)

---

## Memulai

### 1. Pengaturan Sidebar

Sebelum melakukan perhitungan, atur pengaturan di sidebar:

- **Bahasa:** Pilih Indonesia atau English
- **Green Software:**
  - ✅ Cloud Renewable Energy: Aktifkan untuk server hijau
  - ✅ Eco Mode: Aktifkan untuk hemat energi
  - ✅ Dark Mode: Aktifkan untuk hemat baterai
- **Model Perhitungan:**
  - ☐ Model Standar (default)
  - ☑️ Model Banjarnegara: Untuk Cagar Alam Pringombo I

---

## Kalkulator Karbon

### Langkah 1: Input Parameter Stok Karbon

**Tipe Ekosistem:**

- Pilih salah satu: Hutan Primer, Mangrove, Gambut, atau Padang Lamun
- Setiap tipe memiliki karakteristik karbon yang berbeda

**Luas Kawasan (ha):**

- Masukkan total luas kawasan konservasi
- Contoh: 58 ha untuk Cagar Alam Pringombo I

**Diameter Batang Rata-rata (cm):**

- Diameter setinggi dada (DBH) pohon
- Default: 20 cm
- Range: 5-200 cm

**Tinggi Pohon Rata-rata (m):**

- Tinggi rata-rata pohon dominan
- Default: 15 m
- Range: 2-80 m

**Perubahan Tutupan Lahan (LUCC):**

- **Deforestasi:** Luas hutan hilang per tahun (ha/tahun)
- **Reforestasi:** Luas penanaman kembali per tahun (ha/tahun)

### Langkah 2: Input Emisi Operasional

**Scope 1 - Bahan Bakar:**

- Total konsumsi bensin/solar untuk:
  - Patroli
  - Kapal (untuk kawasan laut/pesisir)
  - Kendaraan operasional
- Satuan: Liter/tahun

**Scope 2 - Listrik:**

- Konsumsi listrik fasilitas:
  - Kantor
  - Pos jaga
  - Infrastruktur lainnya
- Satuan: kWh/tahun

**Scope 3 - Lainnya:**

- Volume sampah dari:
  - Wisatawan
  - Operasional harian
- Satuan: ton/tahun

### Langkah 3: Parameter Lanjutan (Opsional)

Klik "⚙️ Parameter Lanjutan" untuk:

**Verifikasi Karbon (SRN):**

- Durasi Proyek: Minimal 20 tahun untuk SRN
- Additionality: Centang jika proyek baru (bukan business as usual)
- Harga Karbon: Default Rp 100.000/tCO2e

**Parameter Geospasial:**

- NDVI: 0-1 (>0.6 = vegetasi sehat)
- pH Air: 6.5-7.5 optimal
- Suhu: 25-30°C optimal

### Langkah 4: Hitung

Klik tombol **"🔬 Hitung Karbon"**

### Interpretasi Hasil

**Metrik Utama:**

1. **Stok Karbon Total (tCO2e)**
   - Jumlah CO2 tersimpan dalam ekosistem
   - Termasuk: AGB + BGB + SOC
   - ±Uncertainty: Tingkat kepastian estimasi

2. **Penyerapan Tahunan (tCO2e/tahun)**
   - Berapa banyak CO2 diserap per tahun
   - Positif = ekosistem menyerap karbon

3. **Emisi Operasional (tCO2e/tahun)**
   - Total emisi dari aktivitas pengelolaan
   - Breakdown: Scope 1, 2, 3

4. **Net Karbon (tCO2e)**
   - Stok + Penyerapan - Emisi
   - Delta: Perubahan tahunan
   - **Positif = Baik**, Negatif = Perlu perbaikan

**Nilai Ekonomi:**

- Potensi nilai jual di bursa karbon
- Berdasarkan harga yang diinput

**Status SRN:**

- ✅ **Eligible:** Memenuhi syarat bursa karbon
- ❌ **Belum Eligible:** Perbaikan diperlukan
  - Periksa issues yang ditampilkan

**Visualisasi:**

1. **Pie Chart Stok Karbon**
   - Proporsi AGB, BGB, SOC
   - Identifikasi komponen dominan

2. **Bar Chart Emisi**
   - Breakdown per Scope
   - Identifikasi sumber emisi terbesar

3. **Proyeksi Multi-Tahun**
   - Tren net karbon 5, 10, 20 tahun
   - Untuk perencanaan jangka panjang

4. **Perbandingan Setara**
   - Stok = berapa pohon ditanam
   - Emisi = berapa mobil berjalan

**Rekomendasi Aksi:**

- Prioritas: TINGGI, SEDANG, RENDAH
- Kategori: Emisi, SRN, Stok Karbon, dll
- Dampak: Estimasi pengaruh jika dilakukan

---

## Peta Geospasial

### Mode Standar

1. Masukkan koordinat kawasan:
   - Latitude Minimum/Maksimum
   - Longitude Minimum/Maksimum

2. Nama kawasan (opsional)

3. Klik **"🗺️ Tampilkan Peta"**

### Mode Banjarnegara

Aktifkan "Gunakan Model Banjarnegara" di sidebar:

- Peta otomatis menampilkan Cagar Alam Pringombo I
- Zona manajemen (Inti 70%, Pemanfaatan 20%, Rehabilitasi 10%)
- Info elevasi dan spesies utama

### Interpretasi Peta

**Warna Polygon:**

- 🟢 Hijau Tua: NDVI tinggi (vegetasi sehat)
- 🟢 Hijau Muda: NDVI sedang
- 🟠 Oranye: NDVI rendah (degradasi)
- 🔴 Merah: NDVI sangat rendah (kritis)

**Layer:**

- OpenStreetMap: Peta dasar
- Satellite: Citra satelit

**Validasi Parameter:**

- Status: Baik / Perhatian / Kritis
- Warning: Parameter yang di luar rentang optimal

---

## Optimasi

### 1. Optimasi Zonasi Kawasan

**Gunakan untuk:**

- Menentukan alokasi zona optimal
- Maksimalkan net karbon
- Seimbangkan konservasi vs pemanfaatan

**Parameter:**

- Maksimal Emisi: Batas emisi yang diizinkan
- Minimal Stok Karbon: Target stok minimum

**Output:**

- Proporsi zona optimal (Inti, Pemanfaatan, Rehabilitasi)
- Net karbon yang dapat dicapai
- Breakdown area dan karbon per zona

**Interpretasi:**

- Zona Inti ≥50%: Prioritas konservasi
- Zona Pemanfaatan: Wisata, penelitian
- Zona Rehabilitasi: Area restorasi

### 2. Optimasi Pengurangan Emisi

**Gunakan untuk:**

- Mencari strategi pengurangan emisi terbaik
- Analisis cost-effectiveness
- Prioritas investasi

**Parameter:**

- Target Pengurangan: % emisi yang ingin dikurangi

**Output:**

- Strategi yang direkomendasikan:
  1. Konversi kendaraan listrik (Scope 1)
  2. Instalasi solar panel (Scope 2)
  3. Composting & waste reduction (Scope 3)
- Estimasi biaya per strategi
- Cost per tCO2e dikurangi

**Tips:**

- Mulai dari strategi dengan cost/tCO2e terendah
- Target 30% adalah target realistis awal

### 3. Rencana Reforestasi

**Gunakan untuk:**

- Menutup gap stok karbon
- Mencapai target stok tertentu
- Estimasi biaya reforestasi

**Parameter:**

- Target Stok Karbon: Target yang ingin dicapai
- Area Tersedia: Luas yang bisa direforestasi
- Jangka Waktu: Berapa tahun untuk mencapai target

**Output:**

- Gap stok karbon saat ini
- Area yang dibutuhkan
- Feasibility dengan area tersedia
- Biaya estimasi (Rp 20 juta/ha)

---

## Simulasi Skenario

### Cara Menggunakan

1. Pastikan sudah melakukan perhitungan di tab Kalkulator Karbon

2. Lihat skenario base (saat ini):
   - Stok, Emisi, Net Karbon

3. Ubah parameter dengan slider:
   - **Deforestasi/Reforestasi:** Lihat dampak perubahan tutupan lahan
   - **Bahan Bakar:** Simulasi pengurangan konsumsi
   - **Listrik:** Simulasi efisiensi energi

4. Hasil simulasi otomatis update real-time

5. Perhatikan delta (perubahan):
   - 🟢 Hijau: Perbaikan
   - 🔴 Merah: Penurunan

### Contoh Skenario

**Skenario 1: Konversi Kendaraan Listrik**

- Kurangi bahan bakar dari 1.000 L → 300 L
- Lihat penurunan emisi Scope 1
- Periksa peningkatan net karbon

**Skenario 2: Reforestasi Agresif**

- Naikkan reforestasi dari 0 → 10 ha/tahun
- Lihat peningkatan stok karbon
- Proyeksikan dalam 10-20 tahun

**Skenario 3: Kombinasi**

- Kurangi bahan bakar 50%
- Tambah reforestasi 5 ha
- Kurangi sampah 30%
- Lihat dampak total

---

## Benchmark

### Perbandingan dengan Cagar Alam Pringombo I

**Data Benchmark:**

- Luas: 58 ha
- Stok: 389 tCO2e/ha
- Total: 22.562 tCO2e
- Sumber: KSDAE & DLH

**Analisis:**

1. **Stok per Hektar:**
   - Anda vs Benchmark
   - Selisih (%)
   - Interpretasi otomatis

2. **Potensi Peningkatan:**
   - Jika stok Anda < benchmark
   - Estimasi berapa tCO2e bisa ditingkatkan

**Gunakan untuk:**

- Self-assessment kualitas kawasan
- Identifikasi area improvement
- Justifikasi budget restorasi

---

## Export Data

### Format CSV

**Cocok untuk:**

- Analisis lebih lanjut di Excel/spreadsheet
- Import ke software statistik
- Data sharing sederhana

**Konten:**

- Parameter input
- Hasil perhitungan utama
- Format tabel

### Format Excel

**Cocok untuk:**

- Presentasi data
- Laporan visual
- Multiple sheets untuk breakdown

**Sheets:**

1. Ringkasan
2. Stok Karbon
3. Emisi
4. Proyeksi
5. Parameter Input

### Format PDF

**Cocok untuk:**

- Laporan resmi
- Dokumentasi proyek
- Submission ke lembaga

**Konten:**

- Header dengan tanggal
- Semua parameter dan hasil
- Proyeksi multi-tahun
- Disclaimer
- Footer dengan kredit

---

## FAQ

### Q1: Seberapa akurat estimasi ini?

**A:** Estimasi bersifat kasar dengan uncertainty ±10-20%. Untuk verifikasi resmi, diperlukan audit lapangan profesional.

### Q2: Apakah bisa digunakan untuk bursa karbon?

**A:** Tools ini hanya untuk screening awal. Verifikasi resmi SRN memerlukan:

- Audit lapangan
- Pengukuran langsung
- Validasi auditor independen

### Q3: Bagaimana jika kawasan saya tidak seperti Banjarnegara?

**A:** Gunakan mode standar dan input parameter sesuai kondisi kawasan Anda. Model Banjarnegara hanya referensi.

### Q4: Kenapa net karbon saya negatif?

**A:** Artinya emisi operasional > penyerapan. Solusi:

- Kurangi emisi (ganti kendaraan, solar panel)
- Tingkatkan stok (reforestasi)
- Optimalkan zonasi

### Q5: Apa beda AGB, BGB, SOC?

**A:**

- **AGB:** Karbon di batang, cabang, daun
- **BGB:** Karbon di akar
- **SOC:** Karbon di tanah/gambut

### Q6: Berapa harga karbon yang realistis?

**A:** Bursa karbon Indonesia (IDXCarbon):

- Range: Rp 30.000 - Rp 150.000/tCO2e
- Default tool: Rp 100.000/tCO2e
- Tergantung jenis proyek dan kualitas kredit

### Q7: Apakah perlu internet untuk peta?

**A:** Ya, peta Folium memerlukan koneksi untuk load tiles. Tapi perhitungan karbon bisa offline.

### Q8: Bagaimana cara menggunakan untuk proposal proyek?

**A:**

1. Hitung baseline (kondisi saat ini)
2. Simulasikan skenario intervensi
3. Tunjukkan delta (peningkatan)
4. Export PDF untuk lampiran
5. Tambahkan disclaimer bahwa perlu audit resmi

---

## Tips & Best Practices

### 🎯 Untuk Perhitungan Akurat

1. **Gunakan data lapangan** jika tersedia (DBH, tinggi, luas)
2. **Cross-check** dengan data satelit atau survei
3. **Update NDVI** berkala dari citra satelit
4. **Catat sumber data** untuk transparansi

### 🎯 Untuk Presentasi

1. **Fokus pada net karbon** (bukan hanya stok)
2. **Gunakan visualisasi** pie chart & proyeksi
3. **Bandingkan dengan benchmark** untuk konteks
4. **Highlight rekomendasi** prioritas tinggi

### 🎯 Untuk Perencanaan

1. **Simulasikan multiple skenario** untuk robustness
2. **Proyeksikan 20 tahun** untuk SRN
3. **Optimalkan zonasi** sebelum implementasi
4. **Estimasi budget** dari rekomendasi optimasi

---

**Selamat menggunakan! Untuk bantuan lebih lanjut, hubungi <cateryatech@proton.me>** 🌳
