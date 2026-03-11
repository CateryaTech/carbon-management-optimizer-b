"""
Configuration file untuk Conservation Area Carbon Management Optimizer
Berisi semua parameter default, konstanta, dan konfigurasi sistem
Author: Ary HH
Email: [cateryatech@proton.me]
"""

# ==================== KONFIGURASI EKOSISTEM ====================
ECOSYSTEM_TYPES = {
    "Hutan Primer": {
        "biomass_density": 0.6,  # g/cm³
        "carbon_carrying_capacity": 500,  # tCO2e/ha
        "sequestration_rate": 10,  # tCO2e/ha/tahun
        "bgb_ratio": 0.24,  # Below Ground Biomass ratio
        "soc_default": 100,  # tC/ha Soil Organic Carbon
    },
    "Mangrove": {
        "biomass_density": 0.7,
        "carbon_carrying_capacity": 600,
        "sequestration_rate": 12,
        "bgb_ratio": 0.30,  # Mangrove memiliki akar yang lebih besar
        "soc_default": 150,
    },
    "Gambut": {
        "biomass_density": 0.5,
        "carbon_carrying_capacity": 800,
        "sequestration_rate": 8,
        "bgb_ratio": 0.20,
        "soc_default": 200,  # Gambut memiliki SOC sangat tinggi
    },
    "Padang Lamun": {
        "biomass_density": 0.4,
        "carbon_carrying_capacity": 300,
        "sequestration_rate": 15,
        "bgb_ratio": 0.35,  # Padang lamun lebih banyak biomassa bawah
        "soc_default": 120,
    }
}

# ==================== PARAMETER STOK KARBON ====================
# Default parameter untuk Above Ground Biomass (AGB)
DEFAULT_DBH = 20  # cm, diameter setinggi dada
DEFAULT_TREE_HEIGHT = 15  # m
DEFAULT_AREA = 100  # ha
CARBON_FRACTION = 0.47  # Fraksi karbon dalam biomassa
CO2_TO_C_RATIO = 44/12  # Konversi C ke CO2e

# Parameter Land Use Change
DEFAULT_LUCC_DEFORESTATION = 0  # ha/tahun
DEFAULT_LUCC_REFORESTATION = 0  # ha/tahun
DEFORESTATION_EMISSION = 10  # tCO2e/ha yang hilang

# ==================== PARAMETER EMISI OPERASIONAL ====================
# Scope 1: Emisi langsung dari bahan bakar
DEFAULT_FUEL_CONSUMPTION = 1000  # L/tahun
FUEL_EMISSION_FACTOR = 2.5  # kgCO2e/L

# Scope 2: Emisi dari konsumsi listrik
DEFAULT_ELECTRICITY = 10000  # kWh/tahun
ELECTRICITY_EMISSION_FACTOR = 0.8  # kgCO2e/kWh (grid Indonesia)

# Scope 3: Emisi tidak langsung
DEFAULT_WASTE_VOLUME = 5  # ton/tahun
WASTE_EMISSION_FACTOR = 0.5  # tCO2e/ton
SUPPLY_CHAIN_RATIO = 0.20  # 20% dari Scope 1+2

# ==================== PARAMETER GEOSPASIAL ====================
# Koordinat default: Banjarnegara, Jawa Tengah
DEFAULT_COORDS = {
    "lat_min": -7.517,  # 7°31′LS
    "lat_max": -7.200,  # 7°12′LS
    "lon_min": 109.385,  # 109°23.1′BT
    "lon_max": 109.513,  # 109°30.8′BT
    "center_lat": -7.370,
    "center_lon": 109.449
}

# Parameter kualitas lingkungan
DEFAULT_PH = 7.0  # pH air
DEFAULT_TEMPERATURE = 28  # °C
DEFAULT_HUMIDITY = 80  # %
DEFAULT_NDVI = 0.7  # Normalized Difference Vegetation Index

# ==================== PARAMETER VERIFIKASI KARBON ====================
# Permanence dan additionality untuk bursa karbon SRN
MIN_PERMANENCE_YEARS = 20  # Minimal durasi proyek
DEFAULT_PERMANENCE_YEARS = 25
DEFAULT_ADDITIONALITY = True  # Proyek baru (tidak business as usual)

# Status registrasi SRN (Sistem Registrasi Nasional)
SRN_STATUS_OPTIONS = ["Available", "Issued", "Retired"]
DEFAULT_SRN_STATUS = "Available"

# Harga karbon (Rupiah per tCO2e)
DEFAULT_CARBON_PRICE = 100000  # Rp 100.000/tCO2e (bursa karbon Indonesia)

# ==================== PARAMETER GREEN SOFTWARE ====================
# Optimasi server dan eco-mode
DEFAULT_RENEWABLE_CLOUD = True
DEFAULT_ECO_MODE = True
DEFAULT_DARK_MODE = True

# Estimasi emisi aplikasi
SERVER_USAGE_PER_SESSION = 0.1  # kWh/sesi
NON_RENEWABLE_EMISSION_FACTOR = 0.3  # kgCO2e/kWh
RENEWABLE_EMISSION_FACTOR = 0.05  # kgCO2e/kWh
ECO_MODE_REDUCTION_FACTOR = 0.8  # 20% pengurangan jika eco-mode aktif

# ==================== PARAMETER OPTIMASI ====================
# Constraint untuk optimasi zonasi
MAX_OPERATIONAL_EMISSION = 100  # tCO2e/tahun
MIN_CARBON_STOCK = 1000  # tCO2e
ZONE_TYPES = ["Zona Inti", "Zona Pemanfaatan", "Zona Rehabilitasi"]

# ==================== UNCERTAINTY & CONFIDENCE ====================
# Error bars untuk uncertainty analysis
DEFAULT_UNCERTAINTY = 0.10  # ±10%
SATELLITE_DATA_UNCERTAINTY = 0.15  # ±15% untuk data satelit
LUCC_UNCERTAINTY = 0.20  # ±20% untuk perubahan tutupan lahan

# ==================== BENCHMARK DATA ====================
# Data referensi untuk perbandingan
BENCHMARK_AREAS = {
    "Cagar Alam Pringombo I": {
        "location": "Banjarnegara, Jawa Tengah",
        "area": 58,  # ha (referensi awal, bisa sampai 100 ha)
        "carbon_stock": 389,  # tCO2e/ha
        "ecosystem_type": "Hutan Primer",
        "total_stock": 22562,  # tCO2e total (58 ha × 389)
        "source": "Data DLH & KSDAE"
    }
}

# ==================== CONVERSION FACTORS ====================
# Untuk perbandingan visual
TREE_EQUIVALENT = 0.025  # tCO2e per pohon dewasa per tahun
CAR_EQUIVALENT = 4.6  # tCO2e per mobil per tahun
HOUSEHOLD_EQUIVALENT = 8.5  # tCO2e per rumah tangga per tahun

# ==================== VISUALISASI ====================
# Color scheme untuk charts
COLOR_SCHEME = {
    "carbon_stock": "#2E7D32",  # Hijau tua
    "sequestration": "#66BB6A",  # Hijau muda
    "scope1": "#D32F2F",  # Merah
    "scope2": "#FF6F00",  # Oranye
    "scope3": "#FFA726",  # Oranye muda
    "net_carbon": "#1976D2",  # Biru
    "background": "#FFFFFF",  # Putih
    "background_dark": "#212121",  # Hitam untuk dark mode
}

# ==================== FORMULA REFERENCES ====================
# Referensi ilmiah untuk formula yang digunakan
REFERENCES = {
    "AGB_formula": "SNI 7725:2011 - Penyusunan inventarisasi hutan menurut kawasan",
    "mangrove_carbon": "Kauffman et al. 2016 - Total ecosystem carbon stocks at the marine-terrestrial interface",
    "peat_carbon": "IPCC 2013 Wetlands Supplement",
    "ghg_protocol": "GHG Protocol Corporate Standard for Scope 1, 2, 3",
    "srn_verification": "KLHK Indonesia - Sistem Registrasi Nasional",
    "green_software": "Green Software Foundation - Software Carbon Intensity"
}

# ==================== BANJARNEGARA SPECIFIC DATA ====================
# Data spesifik untuk kawasan Banjarnegara berdasarkan dokumen KSDAE
BANJARNEGARA_DATA = {
    "cagar_alam_pringombo": {
        "area_range": [58, 100],  # ha
        "avg_carbon_stock": 389,  # tCO2e/ha
        "ecosystem": "Hutan Primer",
        "coordinates": DEFAULT_COORDS,
        "elevation_range": [1000, 2500],  # mdpl
        "main_species": ["Pinus merkusii", "Altingia excelsa", "Schima wallichii"],
        "threats": ["Perambahan", "Kebakaran", "Illegal logging"],
        "management_zone": {
            "core": 0.70,  # 70% zona inti
            "utilization": 0.20,  # 20% zona pemanfaatan
            "rehabilitation": 0.10  # 10% zona rehabilitasi
        }
    }
}

# ==================== LANGUAGE SETTINGS ====================
SUPPORTED_LANGUAGES = ["Indonesia", "English"]
DEFAULT_LANGUAGE = "Indonesia"

# Text translations
TRANSLATIONS = {
    "Indonesia": {
        "title": "Pengoptimal Manajemen Karbon Kawasan Konservasi",
        "subtitle": "Alat perhitungan karbon untuk kawasan konservasi Indonesia",
        "ecosystem": "Tipe Ekosistem",
        "carbon_stock": "Stok Karbon",
        "emissions": "Emisi Operasional",
        "results": "Hasil Perhitungan",
        "visualization": "Visualisasi",
        "recommendations": "Rekomendasi",
    },
    "English": {
        "title": "Conservation Area Carbon Management Optimizer",
        "subtitle": "Carbon calculation tool for Indonesian conservation areas",
        "ecosystem": "Ecosystem Type",
        "carbon_stock": "Carbon Stock",
        "emissions": "Operational Emissions",
        "results": "Calculation Results",
        "visualization": "Visualization",
        "recommendations": "Recommendations",
    }
}

# ==================== APP METADATA ====================
APP_VERSION = "1.0.0"
APP_AUTHOR = "Ary HH"
APP_EMAIL = "cateryatech@proton.me"
APP_DESCRIPTION = """
Tools ini bertujuan meningkatkan manajemen karbon di kawasan konservasi Indonesia, 
membantu pengelola optimasi emisi dan stok untuk keberlanjutan lingkungan, 
bursa karbon, serta edukasi, kritik kebijakan, dan advokasi.
"""

# Disclaimer
DISCLAIMER = """
⚠️ **DISCLAIMER**: Estimasi dalam tool ini bersifat kasar dan tidak menggantikan audit karbon profesional.
Gunakan sebagai panduan awal untuk perencanaan dan edukasi. Untuk verifikasi resmi bursa karbon (SRN),
diperlukan audit lapangan oleh lembaga tersertifikasi.
"""
