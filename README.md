# 🌳 Conservation Area Carbon Management Optimizer

**Pengoptimal Manajemen Karbon Kawasan Konservasi Indonesia**

Aplikasi web untuk perhitungan estimasi stok karbon, emisi operasional, nilai ekonomi karbon, dan verifikasi untuk kawasan konservasi di Indonesia (hutan, mangrove, gambut, padang lamun) dengan integrasi geospasial dan pemantauan digital.

---

## 📋 Deskripsi

Tools ini dirancang khusus untuk membantu pengelola kawasan konservasi di Indonesia dalam:

- **Menghitung** stok karbon dan penyerapan CO2 ekosistem
- **Mengukur** emisi operasional (Scope 1, 2, 3) dari aktivitas pengelolaan
- **Mengestimasi** nilai ekonomi karbon untuk bursa karbon (SRN PPI)
- **Mengoptimasi** alokasi zonasi dan strategi pengurangan emisi
- **Memverifikasi** kelayakan untuk Sistem Registrasi Nasional (SRN)
- **Memvisualisasi** data geospasial dan proyeksi multi-tahun

---

## 🎯 Vision & Tujuan

Tools ini bertujuan meningkatkan manajemen karbon di kawasan konservasi Indonesia, membantu pengelola optimasi emisi dan stok untuk keberlanjutan lingkungan, bursa karbon, serta edukasi, kritik kebijakan, dan advokasi.

---

## ✨ Fitur Utama

### 1. **Kalkulator Karbon Komprehensif**

- Perhitungan stok karbon (Above Ground Biomass, Below Ground Biomass, Soil Organic Carbon)
- Estimasi penyerapan karbon tahunan
- Breakdown emisi operasional (Scope 1, 2, 3)
- Net karbon dengan confidence interval
- Nilai ekonomi untuk bursa karbon

### 2. **Peta Geospasial Interaktif**

- Visualisasi batas kawasan dengan Folium
- Indikator NDVI untuk kesehatan vegetasi
- Zona manajemen (Inti, Pemanfaatan, Rehabilitasi)
- Validasi parameter lingkungan (pH, suhu, kelembaban)

### 3. **Optimasi Manajemen**

- Alokasi zonasi optimal dengan Linear Programming (PuLP)
- Strategi pengurangan emisi berbasis cost-effectiveness
- Rencana reforestasi untuk target stok karbon
- Model khusus Cagar Alam Pringombo I, Banjarnegara

### 4. **Simulasi Skenario "What-If"**

- Real-time calculation dengan slider interaktif
- Proyeksi multi-tahun (5, 10, 20 tahun)
- Perbandingan skenario base vs alternative
- Threshold alerts untuk early warning

### 5. **Benchmark & Perbandingan**

- Perbandingan dengan kawasan referensi (Cagar Alam Pringombo I)
- Analisis gap dan potensi peningkatan
- Data benchmark dari KLHK & KSDAE

### 6. **Export Multi-Format**

- CSV untuk analisis spreadsheet
- Excel dengan multiple sheets
- PDF untuk laporan resmi

### 7. **Green Software**

- Optimasi server rendah karbon
- Eco-mode untuk hemat energi
- Dark mode untuk hemat baterai
- Skor keberlanjutan aplikasi (0-100)

---

## 🚀 Cara Menjalankan

### Prerequisites

- Python 3.8 atau lebih baru
- pip (Python package manager)

### Instalasi

1. **Clone atau download repository ini**

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

1. **Jalankan aplikasi:**

```bash
streamlit run app.py
```

1. **Buka browser di:**

```
http://localhost:8501
```

---

## 📁 Struktur File

```
conservation-carbon-optimizer/
│
├── app.py                      # Aplikasi utama Streamlit
├── config.py                   # Konfigurasi dan konstanta
├── carbon_calculator.py        # Modul perhitungan karbon
├── geospatial_handler.py       # Modul geospasial dan peta
├── optimization.py             # Modul optimasi
├── visualization.py            # Modul visualisasi charts
├── export_handler.py           # Modul export data
├── requirements.txt            # Python dependencies
└── README.md                   # Dokumentasi (file ini)
```

---

## 🔬 Metodologi & Referensi Ilmiah

### Formula Perhitungan

#### **1. Stok Karbon**

**Above Ground Biomass (AGB):**

```
AGB = 0.5 × ρ × (π × (DBH/2)² × H) × area
```

- ρ = densitas kayu (g/cm³)
- DBH = diameter setinggi dada (cm)
- H = tinggi pohon (m)
- area = luas kawasan (ha)

**Below Ground Biomass (BGB):**

```
BGB = AGB × bgb_ratio
```

- bgb_ratio = 0.24-0.35 (tergantung ekosistem)

**Soil Organic Carbon (SOC):**

```
SOC = soc_density × area
```

- soc_density = 100-200 tC/ha (tergantung ekosistem)

**Total Stok:**

```
Total = (AGB + BGB) × 0.47 × (44/12) + SOC × (44/12) - LUCC_loss
```

#### **2. Penyerapan Karbon**

```
Sequestration = rate × area × (1 - degradation_factor)
```

- rate = 8-15 tCO2e/ha/tahun (tergantung ekosistem)

#### **3. Emisi Operasional**

**Scope 1 (Bahan Bakar):**

```
Scope1 = fuel_L × 2.5 kgCO2e/L
```

**Scope 2 (Listrik):**

```
Scope2 = electricity_kWh × 0.8 kgCO2e/kWh
```

**Scope 3 (Lainnya):**

```
Scope3 = waste_ton × 0.5 tCO2e/ton + (Scope1 + Scope2) × 0.20
```

#### **4. Net Karbon**

```
Net = Stok + Penyerapan - Emisi_Total
```

### Referensi

- **SNI 7725:2011** - Penyusunan inventarisasi hutan menurut kawasan
- **Kauffman et al. 2016** - Total ecosystem carbon stocks at the marine-terrestrial interface
- **IPCC 2013 Wetlands Supplement** - Carbon in peatlands
- **GHG Protocol** - Corporate Standard for Scope 1, 2, 3
- **KLHK Indonesia** - Sistem Registrasi Nasional (SRN)
- **Dokumen KSDAE** - Data Cagar Alam Pringombo I, Banjarnegara

---

## 🗺️ Model Banjarnegara

Aplikasi ini dilengkapi dengan **model khusus untuk Cagar Alam Pringombo I, Banjarnegara**, yang mencakup:

- Data benchmark stok karbon: **389 tCO2e/ha**
- Luas: 58-100 ha
- Elevasi: 1000-2500 mdpl
- Spesies utama: Pinus merkusii, Altingia excelsa, Schima wallichii
- Zona manajemen: 70% Inti, 20% Pemanfaatan, 10% Rehabilitasi

Model ini menggunakan data real dari publikasi KSDAE dan dapat digunakan sebagai benchmark untuk kawasan serupa.

---

## 📊 Parameter Input

### Stok Karbon & Penyerapan

- Tipe ekosistem (Hutan Primer, Mangrove, Gambut, Padang Lamun)
- Luas kawasan (ha)
- Diameter batang rata-rata (cm)
- Tinggi pohon rata-rata (m)
- Deforestasi/Reforestasi (ha/tahun)

### Emisi Operasional

- Konsumsi bahan bakar (L/tahun)
- Konsumsi listrik (kWh/tahun)
- Volume sampah (ton/tahun)

### Parameter Geospasial

- Koordinat batas kawasan (lat/lon)
- NDVI (0-1)
- pH air
- Suhu & kelembaban

### Verifikasi Karbon

- Durasi proyek (tahun)
- Additionality (ya/tidak)
- Harga karbon (Rp/tCO2e)

---

## 📈 Output

### Hasil Perhitungan

- Stok karbon total (tCO2e) dengan confidence interval
- Penyerapan tahunan (tCO2e/tahun)
- Emisi operasional breakdown (Scope 1, 2, 3)
- Net karbon
- Nilai ekonomi (Rupiah)
- Status verifikasi SRN

### Visualisasi

- Pie chart distribusi stok karbon (AGB/BGB/SOC)
- Bar chart breakdown emisi per Scope
- Line chart proyeksi multi-tahun
- Peta geospasial interaktif dengan zona manajemen
- Infografis perbandingan (setara pohon/mobil/rumah tangga)

### Rekomendasi

- Actionable recommendations berdasarkan hasil
- Strategi pengurangan emisi
- Rencana reforestasi
- Mitigasi ancaman (untuk model Banjarnegara)

---

## ⚠️ Disclaimer

**PENTING:** Estimasi dalam tool ini bersifat kasar dan **TIDAK menggantikan audit karbon profesional**.

Gunakan sebagai:

- ✅ Panduan awal untuk perencanaan
- ✅ Tools edukasi dan awareness
- ✅ Basis untuk kritik kebijakan dan advokasi
- ✅ Screening awal sebelum audit formal

Untuk verifikasi resmi bursa karbon (SRN), diperlukan:

- Audit lapangan oleh lembaga tersertifikasi
- Pengukuran langsung dengan metodologi standar
- Validasi oleh auditor independen

---

## 🔒 Lisensi & Penggunaan

**Non Open-Source Software**

© 2026 Haryati. All Rights Reserved.

Software ini **TIDAK** open-source dan **TIDAK** untuk kolaborasi publik atau distribusi bebas.

### Pembatasan

- ❌ Tidak ada lisensi open-source (MIT, GPL, dll)
- ❌ Tidak ada contributing guidelines
- ❌ Tidak ada call-to-action untuk kolaborasi
- ❌ Tidak boleh didistribusikan atau dimodifikasi tanpa izin

### Penggunaan yang Diizinkan

- ✅ Penggunaan pribadi untuk perhitungan kawasan konservasi
- ✅ Edukasi dan peningkatan awareness
- ✅ Kritik kebijakan dan advokasi
- ✅ Penelitian (dengan atribusi yang jelas)

Untuk pertanyaan penggunaan komersial atau kolaborasi, hubungi:

**Ary HH**  
📧 Email: <aryztech@proton.me>

---

## 🛠️ Teknologi

- **Framework:** Streamlit (Python web app)
- **Data Processing:** Pandas, NumPy
- **Visualization:** Matplotlib
- **Geospatial:** Folium
- **Optimization:** PuLP (Linear Programming)
- **Export:** FPDF, OpenPyXL

---

## 📞 Kontak

**Author:** Ary HH  
**Email:** <cateryatech@proton.me>  
**Version:** 1.0.0  
**Last Updated:** February 2026

---

## 🌟 Kontribusi pada Keberlanjutan

Tools ini mendukung:

1. **SDGs (Sustainable Development Goals)**
   - Goal 13: Climate Action
   - Goal 15: Life on Land

2. **Paris Agreement** - Kontribusi pengurangan emisi Indonesia

3. **Bursa Karbon Indonesia (IDXCarbon)** - Fasilitasi perdagangan karbon

4. **Kebijakan KLHK** - Sistem Registrasi Nasional (SRN)

---

**Terima kasih telah menggunakan Conservation Area Carbon Management Optimizer!** 🌳🌍

*Mari bersama-sama menjaga kelestarian kawasan konservasi Indonesia untuk generasi mendatang.*
