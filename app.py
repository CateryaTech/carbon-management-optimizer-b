"""
Conservation Area Carbon Management Optimizer
Aplikasi web untuk perhitungan dan optimasi karbon kawasan konservasi Indonesia

Author: Ary HH
Email: [cateryatech@proton.me]
Version: 1.0.0
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import io

# Import modul internal
from config import *
from carbon_calculator import calculate_comprehensive_carbon, BanjarnegaraCarbonModel
from geospatial_handler import create_conservation_map, GeospatialHandler, BanjarnegaGeoHandler
from optimization import CarbonOptimizer, BanjarnegaraCarbonOptimizer, generate_actionable_recommendations
from visualization import *
from export_handler import export_to_csv, export_to_excel, export_to_pdf


# ==================== PAGE CONFIG ====================
st.set_page_config(
    page_title="Conservation Carbon Optimizer",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== CUSTOM CSS ====================
def load_custom_css(dark_mode=False):
    """Load custom CSS untuk styling"""
    bg_color = "#1E1E1E" if dark_mode else "#FFFFFF"
    text_color = "#FFFFFF" if dark_mode else "#000000"
    card_bg = "#2D2D2D" if dark_mode else "#F0F2F6"
    
    st.markdown(f"""
    <style>
        .main {{
            background-color: {bg_color};
            color: {text_color};
        }}
        .stButton>button {{
            width: 100%;
            border-radius: 5px;
            font-weight: bold;
        }}
        .metric-card {{
            background-color: {card_bg};
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            margin: 10px 0;
        }}
        .warning-box {{
            background-color: #FFF3CD;
            border-left: 5px solid #FFC107;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
            color: #000;
        }}
        .success-box {{
            background-color: #D4EDDA;
            border-left: 5px solid #28A745;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
            color: #000;
        }}
        .danger-box {{
            background-color: #F8D7DA;
            border-left: 5px solid #DC3545;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
            color: #000;
        }}
        h1, h2, h3 {{
            color: {text_color};
        }}
        .footer {{
            text-align: center;
            padding: 20px;
            margin-top: 50px;
            border-top: 1px solid #ddd;
            color: {text_color};
        }}
    </style>
    """, unsafe_allow_html=True)


# ==================== HELPER FUNCTIONS ====================
def format_number(num, decimals=2, suffix=""):
    """Format angka dengan pemisah ribuan"""
    if pd.isna(num):
        return "N/A"
    formatted = f"{num:,.{decimals}f}"
    return f"{formatted} {suffix}".strip()


def display_metric_card(title, value, delta=None, help_text=None):
    """Tampilkan metric dalam card"""
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        st.metric(label=title, value=value, delta=delta, help=help_text)


def calculate_green_software_score(renewable_cloud, eco_mode, dark_mode):
    """
    Hitung skor green software (0-100)
    """
    score = 50  # Base score
    
    if renewable_cloud:
        score += 25
    if eco_mode:
        score += 15
    if dark_mode:
        score += 10
    
    return min(100, score)


def calculate_app_emissions(renewable_cloud, eco_mode):
    """
    Hitung estimasi emisi aplikasi
    """
    emission_factor = RENEWABLE_EMISSION_FACTOR if renewable_cloud else NON_RENEWABLE_EMISSION_FACTOR
    reduction = ECO_MODE_REDUCTION_FACTOR if eco_mode else 1.0
    
    app_emissions = SERVER_USAGE_PER_SESSION * emission_factor * reduction
    
    return app_emissions


# ==================== MAIN APP ====================
def main():
    # ==================== SIDEBAR ====================
    with st.sidebar:
        st.image("https://img.icons8.com/color/96/000000/forest.png", width=80)
        st.title("⚙️ Pengaturan")
        
        # Language selector
        language = st.selectbox(
            "🌐 Bahasa / Language",
            SUPPORTED_LANGUAGES,
            index=0
        )
        
        # Separator
        st.markdown("---")
        
        # Green Software Settings
        st.subheader("♻️ Green Software")
        
        renewable_cloud = st.checkbox(
            "Cloud Renewable Energy",
            value=DEFAULT_RENEWABLE_CLOUD,
            help="Gunakan server dengan energi terbarukan"
        )
        
        eco_mode = st.checkbox(
            "Eco Mode",
            value=DEFAULT_ECO_MODE,
            help="Aktifkan mode hemat energi"
        )
        
        dark_mode = st.checkbox(
            "Dark Mode",
            value=DEFAULT_DARK_MODE,
            help="Tema gelap untuk hemat baterai"
        )
        
        # Calculate green score
        green_score = calculate_green_software_score(renewable_cloud, eco_mode, dark_mode)
        app_emissions = calculate_app_emissions(renewable_cloud, eco_mode)
        
        st.metric(
            "Skor Green App",
            f"{green_score}/100",
            help="Skor keberlanjutan aplikasi"
        )
        
        st.caption(f"Emisi app: ~{app_emissions*1000:.2f} gCO2e/sesi")
        
        # Separator
        st.markdown("---")
        
        # Model selector
        st.subheader("🎯 Model Perhitungan")
        
        use_banjarnegara = st.checkbox(
            "Gunakan Model Banjarnegara",
            value=False,
            help="Model khusus Cagar Alam Pringombo I, Banjarnegara"
        )
        
        # Info
        st.markdown("---")
        st.caption(f"Version {APP_VERSION}")
        st.caption(f"© 2026 {APP_AUTHOR}")
    
    # Load CSS
    load_custom_css(dark_mode)
    
    # ==================== HEADER ====================
    col1, col2 = st.columns([3, 1])
    
    with col1:
        if language == "Indonesia":
            st.title("🌳 Pengoptimal Manajemen Karbon Kawasan Konservasi")
            st.markdown("**Alat perhitungan karbon untuk kawasan konservasi Indonesia**")
        else:
            st.title("🌳 Conservation Area Carbon Management Optimizer")
            st.markdown("**Carbon calculation tool for Indonesian conservation areas**")
    
    with col2:
        st.image("https://img.icons8.com/fluency/96/000000/leave.png", width=100)
    
    # Vision
    with st.expander("📖 Vision & Tujuan", expanded=False):
        st.markdown(APP_DESCRIPTION)
        st.markdown(DISCLAIMER)
    
    # ==================== TABS ====================
    tabs = st.tabs([
        "📊 Kalkulator Karbon",
        "🗺️ Peta Geospasial",
        "🎯 Optimasi",
        "🔍 Simulasi Skenario",
        "📈 Benchmark",
        "📥 Export Data"
    ])
    
    # ==================== TAB 1: KALKULATOR KARBON ====================
    with tabs[0]:
        st.header("📊 Kalkulator Karbon")
        
        # Input sections
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🌲 Stok Karbon & Penyerapan")
            
            if not use_banjarnegara:
                ecosystem_type = st.selectbox(
                    "Tipe Ekosistem",
                    list(ECOSYSTEM_TYPES.keys()),
                    help="Pilih tipe ekosistem kawasan konservasi"
                )
            else:
                ecosystem_type = "Hutan Primer"
                st.info("Model Banjarnegara: Hutan Primer")
            
            area = st.number_input(
                "Luas Kawasan (ha)",
                min_value=1.0,
                max_value=100000.0,
                value=58.0 if use_banjarnegara else float(DEFAULT_AREA),
                step=1.0,
                help="Luas total kawasan konservasi"
            )
            
            if not use_banjarnegara:
                dbh = st.number_input(
                    "Diameter Batang Rata-rata (cm)",
                    min_value=5.0,
                    max_value=200.0,
                    value=float(DEFAULT_DBH),
                    step=1.0,
                    help="Diameter setinggi dada (DBH) rata-rata pohon"
                )
                
                height = st.number_input(
                    "Tinggi Pohon Rata-rata (m)",
                    min_value=2.0,
                    max_value=80.0,
                    value=float(DEFAULT_TREE_HEIGHT),
                    step=1.0,
                    help="Tinggi rata-rata pohon"
                )
            else:
                dbh = DEFAULT_DBH
                height = DEFAULT_TREE_HEIGHT
            
            st.markdown("**Perubahan Tutupan Lahan (LUCC)**")
            
            col_def, col_ref = st.columns(2)
            with col_def:
                deforestation_area = st.number_input(
                    "Deforestasi (ha/tahun)",
                    min_value=0.0,
                    max_value=area,
                    value=float(DEFAULT_LUCC_DEFORESTATION),
                    step=0.1,
                    help="Luas hutan yang hilang per tahun"
                )
            
            with col_ref:
                reforestation_area = st.number_input(
                    "Reforestasi (ha/tahun)",
                    min_value=0.0,
                    max_value=1000.0,
                    value=float(DEFAULT_LUCC_REFORESTATION),
                    step=0.1,
                    help="Luas penanaman kembali per tahun"
                )
        
        with col2:
            st.subheader("⚡ Emisi Operasional")
            
            st.markdown("**Scope 1: Bahan Bakar**")
            fuel_consumption = st.number_input(
                "Konsumsi Bahan Bakar (L/tahun)",
                min_value=0.0,
                max_value=1000000.0,
                value=float(DEFAULT_FUEL_CONSUMPTION),
                step=100.0,
                help="Total konsumsi bensin/solar untuk patroli, kapal, dll"
            )
            
            st.markdown("**Scope 2: Listrik**")
            electricity = st.number_input(
                "Konsumsi Listrik (kWh/tahun)",
                min_value=0.0,
                max_value=10000000.0,
                value=float(DEFAULT_ELECTRICITY),
                step=1000.0,
                help="Total konsumsi listrik fasilitas"
            )
            
            st.markdown("**Scope 3: Lainnya**")
            waste_volume = st.number_input(
                "Volume Sampah (ton/tahun)",
                min_value=0.0,
                max_value=10000.0,
                value=float(DEFAULT_WASTE_VOLUME),
                step=0.5,
                help="Volume sampah dari wisatawan dan operasional"
            )
        
        # Parameter tambahan
        with st.expander("⚙️ Parameter Lanjutan", expanded=False):
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("**Verifikasi Karbon (SRN)**")
                
                permanence_years = st.number_input(
                    "Durasi Proyek (tahun)",
                    min_value=1,
                    max_value=100,
                    value=DEFAULT_PERMANENCE_YEARS,
                    help="Minimal 20 tahun untuk SRN"
                )
                
                additionality = st.checkbox(
                    "Proyek Memiliki Additionality",
                    value=DEFAULT_ADDITIONALITY,
                    help="Bukan business as usual"
                )
                
                carbon_price = st.number_input(
                    "Harga Karbon (Rp/tCO2e)",
                    min_value=0,
                    max_value=10000000,
                    value=DEFAULT_CARBON_PRICE,
                    step=10000,
                    help="Harga per tCO2e untuk bursa karbon"
                )
            
            with col2:
                st.markdown("**Parameter Geospasial**")
                
                ndvi = st.slider(
                    "NDVI (Vegetation Index)",
                    min_value=0.0,
                    max_value=1.0,
                    value=DEFAULT_NDVI,
                    step=0.01,
                    help="0-0.2: Kritis, 0.2-0.4: Degradasi, >0.6: Sehat"
                )
                
                ph_water = st.number_input(
                    "pH Air",
                    min_value=0.0,
                    max_value=14.0,
                    value=DEFAULT_PH,
                    step=0.1,
                    help="pH air untuk ekosistem akuatik (mangrove, dll)"
                )
                
                temperature = st.number_input(
                    "Suhu Rata-rata (°C)",
                    min_value=-10.0,
                    max_value=50.0,
                    value=float(DEFAULT_TEMPERATURE),
                    step=0.5
                )
        
        # Calculate button
        st.markdown("---")
        
        if st.button("🔬 Hitung Karbon", type="primary", use_container_width=True):
            with st.spinner("Menghitung..."):
                # Perform calculation
                results = calculate_comprehensive_carbon(
                    ecosystem_type=ecosystem_type,
                    area=area,
                    dbh=dbh,
                    height=height,
                    deforestation_area=deforestation_area,
                    reforestation_area=reforestation_area,
                    fuel_consumption=fuel_consumption,
                    electricity_consumption=electricity,
                    waste_volume=waste_volume,
                    permanence_years=permanence_years,
                    additionality=additionality,
                    carbon_price=carbon_price,
                    use_banjarnegara_model=use_banjarnegara
                )
                
                # Store in session state
                st.session_state['calculation_results'] = results
                st.session_state['input_params'] = {
                    'ecosystem_type': ecosystem_type,
                    'area': area,
                    'dbh': dbh,
                    'height': height,
                    'deforestation': deforestation_area,
                    'reforestation': reforestation_area,
                    'fuel': fuel_consumption,
                    'electricity': electricity,
                    'waste': waste_volume,
                    'ndvi': ndvi,
                    'ph': ph_water,
                    'temperature': temperature,
                    'permanence_years': permanence_years,
                    'additionality': additionality,
                    'carbon_price': carbon_price,
                    'use_banjarnegara': use_banjarnegara
                }
                
                st.success("✅ Perhitungan selesai!")
        
        # Display results if available
        if 'calculation_results' in st.session_state:
            results = st.session_state['calculation_results']
            
            st.markdown("---")
            st.header("📈 Hasil Perhitungan")
            
            # Main metrics
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                stock = results['carbon_stock']['total_stock']
                uncertainty = results['carbon_stock']['uncertainty']
                st.metric(
                    "Stok Karbon Total",
                    format_number(stock, 0, "tCO2e"),
                    delta=f"±{format_number(uncertainty, 0, 'tCO2e')}",
                    help="Total karbon tersimpan dalam ekosistem"
                )
            
            with col2:
                seq = results['sequestration']['annual_rate']
                st.metric(
                    "Penyerapan Tahunan",
                    format_number(seq, 1, "tCO2e/tahun"),
                    delta="Positif" if seq > 0 else "Netral",
                    delta_color="normal",
                    help="Penyerapan karbon per tahun"
                )
            
            with col3:
                emis = results['emissions']['total_emissions']
                st.metric(
                    "Emisi Operasional",
                    format_number(emis, 1, "tCO2e/tahun"),
                    delta="Negatif",
                    delta_color="inverse",
                    help="Total emisi dari operasional"
                )
            
            with col4:
                net = results['net_carbon']['current_net']
                annual_change = results['net_carbon']['annual_change']
                st.metric(
                    "Net Karbon",
                    format_number(net, 0, "tCO2e"),
                    delta=format_number(annual_change, 1, "tCO2e/tahun"),
                    delta_color="normal" if annual_change >= 0 else "inverse",
                    help="Stok bersih setelah dikurangi emisi"
                )
            
            # Economic value
            st.markdown("### 💰 Nilai Ekonomi")
            
            col1, col2 = st.columns(2)
            
            with col1:
                econ_value = results['economic_value']['total_value_idr']
                tradeable = results['economic_value']['tradeable_carbon']
                
                st.metric(
                    "Nilai Ekonomi Karbon",
                    f"Rp {format_number(econ_value, 0)}",
                    help=f"Berdasarkan harga Rp {format_number(carbon_price, 0)}/tCO2e"
                )
                
                st.caption(f"Karbon yang dapat diperdagangkan: {format_number(tradeable, 0, 'tCO2e')}")
            
            with col2:
                # SRN Verification
                srn = results['srn_verification']
                
                if srn['eligible']:
                    st.markdown('<div class="success-box"><b>✅ Eligible untuk SRN</b><br>'
                              'Proyek memenuhi syarat Sistem Registrasi Nasional</div>',
                              unsafe_allow_html=True)
                else:
                    issues_text = "<br>• ".join(srn['issues'])
                    st.markdown(f'<div class="danger-box"><b>❌ Belum Eligible untuk SRN</b><br>'
                              f'Perbaikan diperlukan:<br>• {issues_text}</div>',
                              unsafe_allow_html=True)
            
            # Breakdown charts
            st.markdown("### 📊 Visualisasi Breakdown")
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Carbon stock breakdown
                fig_stock = create_carbon_stock_breakdown_chart(
                    results['carbon_stock'], dark_mode
                )
                st.pyplot(fig_stock)
            
            with col2:
                # Emissions breakdown
                fig_emissions = create_emissions_breakdown_chart(
                    results['emissions'], dark_mode
                )
                st.pyplot(fig_emissions)
            
            # Comparison chart
            st.markdown("### ⚖️ Perbandingan Stok vs Emisi")
            
            fig_comparison = create_net_carbon_comparison_chart(
                results['carbon_stock']['total_stock'],
                results['sequestration']['annual_rate'],
                results['emissions']['total_emissions'],
                dark_mode
            )
            st.pyplot(fig_comparison)
            
            # Projection chart
            st.markdown("### 📅 Proyeksi Multi-Tahun")
            
            projections = results['net_carbon']['projections']
            fig_projection = create_projection_chart(projections, dark_mode)
            st.pyplot(fig_projection)
            
            # Comparisons
            st.markdown("### 🔍 Perbandingan Setara")
            
            comparisons = results['comparisons']
            fig_infographic = create_comparison_infographic(
                comparisons,
                results['carbon_stock']['total_stock'],
                dark_mode
            )
            st.pyplot(fig_infographic)
            
            # Recommendations
            st.markdown("### 💡 Rekomendasi Aksi")
            
            recommendations = generate_actionable_recommendations(results)
            
            for i, rec in enumerate(recommendations[:5], 1):  # Top 5
                priority_color = {
                    "TINGGI": "danger",
                    "SEDANG": "warning",
                    "RENDAH": "success"
                }.get(rec['priority'], "warning")
                
                box_class = f"{priority_color}-box"
                
                st.markdown(
                    f'<div class="{box_class}">'
                    f'<b>{i}. [{rec["priority"]}] {rec["category"]}</b><br>'
                    f'{rec["action"]}<br>'
                    f'<small><i>Dampak: {rec["impact"]}</i></small>'
                    f'</div>',
                    unsafe_allow_html=True
                )
    
    # ==================== TAB 2: PETA GEOSPASIAL ====================
    with tabs[1]:
        st.header("🗺️ Peta Geospasial Kawasan")
        
        if use_banjarnegara:
            st.info("📍 Menampilkan peta Cagar Alam Pringombo I, Banjarnegara")
            
            # Get geo handler
            geo_handler = BanjarnegaGeoHandler()
            
            # Display map
            conservation_map = geo_handler.create_pringombo_map(show_zones=True)
            
            # Show map in Streamlit
            st.components.v1.html(conservation_map._repr_html_(), height=600)
            
            # Additional info
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 📊 Informasi Kawasan")
                
                elevation = geo_handler.get_elevation_profile()
                
                st.write(f"**Elevasi:** {elevation['min_elevation']}-{elevation['max_elevation']} mdpl")
                st.write(f"**Klasifikasi:** {elevation['classification']}")
                st.write(f"**Koordinat Pusat:** {DEFAULT_COORDS['center_lat']:.4f}°S, {DEFAULT_COORDS['center_lon']:.4f}°E")
            
            with col2:
                st.markdown("#### 🌱 Spesies Utama")
                
                species_info = geo_handler.get_species_info()
                
                for species in species_info['main_species']:
                    carbon_info = species_info['carbon_potential'].get(species, {})
                    st.write(f"• **{species}**")
                    st.caption(f"  Potensi karbon: {carbon_info.get('storage', 'N/A')}")
        else:
            st.info("📍 Masukkan koordinat kawasan konservasi Anda")
            
            col1, col2 = st.columns(2)
            
            with col1:
                lat_min = st.number_input("Latitude Minimum", value=DEFAULT_COORDS['lat_min'], format="%.6f")
                lon_min = st.number_input("Longitude Minimum", value=DEFAULT_COORDS['lon_min'], format="%.6f")
            
            with col2:
                lat_max = st.number_input("Latitude Maksimum", value=DEFAULT_COORDS['lat_max'], format="%.6f")
                lon_max = st.number_input("Longitude Maksimum", value=DEFAULT_COORDS['lon_max'], format="%.6f")
            
            area_name = st.text_input("Nama Kawasan", value="Kawasan Konservasi")
            
            if st.button("🗺️ Tampilkan Peta"):
                custom_coords = {
                    'lat_min': lat_min,
                    'lat_max': lat_max,
                    'lon_min': lon_min,
                    'lon_max': lon_max,
                    'center_lat': (lat_min + lat_max) / 2,
                    'center_lon': (lon_min + lon_max) / 2
                }
                
                conservation_map = create_conservation_map(
                    coords=custom_coords,
                    ecosystem_type=st.session_state.get('input_params', {}).get('ecosystem_type', 'Hutan Primer'),
                    ndvi=st.session_state.get('input_params', {}).get('ndvi', DEFAULT_NDVI),
                    area_name=area_name
                )
                
                st.components.v1.html(conservation_map._repr_html_(), height=600)
        
        # Environmental parameters validation
        if 'input_params' in st.session_state:
            st.markdown("---")
            st.markdown("#### 🌡️ Validasi Parameter Lingkungan")
            
            params = st.session_state['input_params']
            geo_handler = GeospatialHandler()
            
            validation = geo_handler.validate_environmental_parameters(
                ph=params.get('ph', DEFAULT_PH),
                temperature=params.get('temperature', DEFAULT_TEMPERATURE),
                humidity=80,  # default
                ndvi=params.get('ndvi', DEFAULT_NDVI)
            )
            
            status_color = {
                "Baik": "success",
                "Perhatian": "warning",
                "Kritis": "danger"
            }.get(validation['status'], "warning")
            
            st.markdown(f'<div class="{status_color}-box">'
                       f'<b>Status: {validation["status"]}</b></div>',
                       unsafe_allow_html=True)
            
            if validation['warnings']:
                st.warning("⚠️ Peringatan:")
                for warning in validation['warnings']:
                    st.write(f"• {warning}")
    
    # ==================== TAB 3: OPTIMASI ====================
    with tabs[2]:
        st.header("🎯 Optimasi Manajemen Karbon")
        
        if 'calculation_results' not in st.session_state:
            st.warning("⚠️ Silakan hitung karbon terlebih dahulu di tab 'Kalkulator Karbon'")
        else:
            results = st.session_state['calculation_results']
            params = st.session_state['input_params']
            
            # Optimization options
            st.markdown("### ⚙️ Pilih Jenis Optimasi")
            
            opt_type = st.radio(
                "Tipe Optimasi:",
                ["Optimasi Zonasi Kawasan", "Optimasi Pengurangan Emisi", "Rencana Reforestasi"],
                horizontal=True
            )
            
            if opt_type == "Optimasi Zonasi Kawasan":
                st.markdown("#### 🗺️ Optimasi Alokasi Zona")
                st.write("Mencari alokasi zona optimal untuk maksimalkan net karbon")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    max_emissions = st.number_input(
                        "Maksimal Emisi (tCO2e/tahun)",
                        min_value=0.0,
                        value=float(MAX_OPERATIONAL_EMISSION),
                        step=10.0
                    )
                
                with col2:
                    min_stock = st.number_input(
                        "Minimal Stok Karbon (tCO2e)",
                        min_value=0.0,
                        value=float(MIN_CARBON_STOCK),
                        step=100.0
                    )
                
                if st.button("🔍 Optimasi Zonasi"):
                    with st.spinner("Mengoptimalkan..."):
                        if use_banjarnegara:
                            optimizer = BanjarnegaraCarbonOptimizer()
                            opt_results = optimizer.optimize_pringombo_management(
                                current_area=params['area']
                            )
                            zone_opt = opt_results['zone_optimization']
                        else:
                            optimizer = CarbonOptimizer(params['ecosystem_type'])
                            zone_opt = optimizer.optimize_zone_allocation(
                                total_area=params['area'],
                                max_emissions=max_emissions,
                                min_carbon_stock=min_stock
                            )
                        
                        if zone_opt['status'] == 'Optimal':
                            st.success("✅ Solusi optimal ditemukan!")
                            
                            # Display results
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                st.metric(
                                    "Net Karbon Optimal",
                                    format_number(zone_opt['optimal_net_carbon'], 1, "tCO2e/tahun")
                                )
                            
                            with col2:
                                st.write("**Alokasi Zona:**")
                                st.write(f"• Zona Inti: {zone_opt['zone_core']*100:.1f}%")
                                st.write(f"• Zona Pemanfaatan: {zone_opt['zone_utilization']*100:.1f}%")
                                st.write(f"• Zona Rehabilitasi: {zone_opt['zone_rehabilitation']*100:.1f}%")
                            
                            # Visualization
                            fig_zone = create_zone_allocation_chart(zone_opt, dark_mode)
                            st.pyplot(fig_zone)
                            
                            # Detailed breakdown
                            with st.expander("📋 Detail Breakdown"):
                                st.write("**Luas per Zona:**")
                                for zone, area_val in zone_opt.get('area_breakdown', {}).items():
                                    st.write(f"• {zone}: {area_val:.2f} ha")
                                
                                st.write("**Karbon per Zona:**")
                                for zone, carbon in zone_opt.get('carbon_breakdown', {}).items():
                                    st.write(f"• {zone}: {carbon:.2f} tCO2e/tahun")
                        else:
                            st.error("❌ Tidak ada solusi optimal dengan constraint yang diberikan")
                            st.write("Coba relax constraint atau ubah parameter")
            
            elif opt_type == "Optimasi Pengurangan Emisi":
                st.markdown("#### 🔻 Strategi Pengurangan Emisi")
                
                target_reduction = st.slider(
                    "Target Pengurangan Emisi (%)",
                    min_value=10,
                    max_value=80,
                    value=30,
                    step=5
                ) / 100
                
                if st.button("🔍 Cari Strategi Optimal"):
                    with st.spinner("Menganalisis..."):
                        optimizer = CarbonOptimizer(params['ecosystem_type'])
                        
                        emis_opt = optimizer.optimize_emission_reduction(
                            current_scope1=results['emissions']['scope1'],
                            current_scope2=results['emissions']['scope2'],
                            current_scope3=results['emissions']['scope3'],
                            target_reduction=target_reduction
                        )
                        
                        st.success("✅ Analisis selesai!")
                        
                        # Summary
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            st.metric("Emisi Saat Ini", 
                                     format_number(emis_opt['current_emissions'], 1, "tCO2e"))
                        
                        with col2:
                            st.metric("Target Emisi",
                                     format_number(emis_opt['target_emissions'], 1, "tCO2e"))
                        
                        with col3:
                            st.metric("Target Reduksi",
                                     format_number(emis_opt['target_reduction_tco2e'], 1, "tCO2e"))
                        
                        # Strategies
                        st.markdown("#### 📋 Strategi yang Direkomendasikan")
                        
                        if emis_opt['meets_target']:
                            st.success("✅ Target dapat dicapai dengan strategi berikut:")
                        else:
                            st.warning("⚠️ Target mungkin tidak tercapai penuh, tapi ini langkah terbaik:")
                        
                        for i, strategy in enumerate(emis_opt['recommended_strategies'], 1):
                            st.markdown(
                                f'<div class="metric-card">'
                                f'<b>{i}. {strategy["strategy"]}</b> ({strategy["scope"]})<br>'
                                f'Pengurangan: <b>{format_number(strategy["reduction_tco2e"], 1, "tCO2e")}</b><br>'
                                f'Investasi: <b>Rp {format_number(strategy["cost_idr"], 0)}</b><br>'
                                f'Cost-effectiveness: <b>Rp {format_number(strategy["cost_per_tco2e"], 0)}/tCO2e</b>'
                                f'</div>',
                                unsafe_allow_html=True
                            )
                        
                        st.markdown(f"**Total Investasi:** Rp {format_number(emis_opt['total_investment_needed'], 0)}")
            
            else:  # Rencana Reforestasi
                st.markdown("#### 🌱 Rencana Reforestasi")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    target_stock = st.number_input(
                        "Target Stok Karbon (tCO2e)",
                        min_value=0.0,
                        value=float(results['carbon_stock']['total_stock'] * 1.5),
                        step=100.0
                    )
                
                with col2:
                    available_area = st.number_input(
                        "Area Tersedia untuk Reforestasi (ha)",
                        min_value=0.0,
                        value=10.0,
                        step=1.0
                    )
                
                reforest_years = st.slider(
                    "Jangka Waktu (tahun)",
                    min_value=1,
                    max_value=50,
                    value=10,
                    step=1
                )
                
                if st.button("🔍 Buat Rencana"):
                    with st.spinner("Merencanakan..."):
                        optimizer = CarbonOptimizer(params['ecosystem_type'])
                        
                        reforest_plan = optimizer.suggest_reforestation_plan(
                            current_stock=results['carbon_stock']['total_stock'],
                            target_stock=target_stock,
                            available_area=available_area,
                            years=reforest_years
                        )
                        
                        if not reforest_plan['needed']:
                            st.success("✅ " + reforest_plan['message'])
                        else:
                            st.write("**Analisis Reforestasi:**")
                            
                            st.metric("Gap Stok Karbon",
                                     format_number(reforest_plan['stock_gap'], 0, "tCO2e"))
                            
                            st.metric("Area yang Dibutuhkan",
                                     format_number(reforest_plan['area_needed'], 1, "ha"))
                            
                            if reforest_plan['feasible_with_available_area']:
                                st.success("✅ Feasible dengan area tersedia!")
                                st.write(f"**Rekomendasi:** {reforest_plan['recommendation']}")
                                
                                col1, col2 = st.columns(2)
                                
                                with col1:
                                    st.metric("Penanaman per Tahun",
                                             format_number(reforest_plan['annual_planting'], 1, "ha/tahun"))
                                
                                with col2:
                                    st.metric("Biaya per Tahun",
                                             f"Rp {format_number(reforest_plan.get('annual_cost', 0), 0)}")
                            else:
                                st.warning("⚠️ Diperlukan penyesuaian")
                                st.write(f"**Rekomendasi:** {reforest_plan['recommendation']}")
                                st.metric("Waktu yang Diperlukan",
                                         format_number(reforest_plan['adjusted_years'], 1, "tahun"))
                            
                            st.metric("Total Estimasi Biaya",
                                     f"Rp {format_number(reforest_plan['total_cost_estimate'], 0)}")
    
    # ==================== TAB 4: SIMULASI SKENARIO ====================
    with tabs[3]:
        st.header("🔍 Simulasi Skenario \"What-If\"")
        
        if 'calculation_results' not in st.session_state:
            st.warning("⚠️ Silakan hitung karbon terlebih dahulu di tab 'Kalkulator Karbon'")
        else:
            st.write("Ubah parameter dan lihat dampaknya terhadap net karbon secara real-time")
            
            params = st.session_state['input_params']
            base_results = st.session_state['calculation_results']
            
            st.markdown("### 📊 Skenario Base (Saat Ini)")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Stok Karbon",
                         format_number(base_results['carbon_stock']['total_stock'], 0, "tCO2e"))
            
            with col2:
                st.metric("Emisi Operasional",
                         format_number(base_results['emissions']['total_emissions'], 1, "tCO2e"))
            
            with col3:
                st.metric("Net Karbon",
                         format_number(base_results['net_carbon']['current_net'], 0, "tCO2e"))
            
            st.markdown("---")
            st.markdown("### 🎚️ Ubah Parameter")
            
            # Sliders untuk simulasi
            col1, col2 = st.columns(2)
            
            with col1:
                sim_deforestation = st.slider(
                    "Deforestasi (ha/tahun)",
                    min_value=0.0,
                    max_value=params['area'],
                    value=params.get('deforestation', 0.0),
                    step=0.5,
                    key="sim_deforestation"
                )
                
                sim_reforestation = st.slider(
                    "Reforestasi (ha/tahun)",
                    min_value=0.0,
                    max_value=100.0,
                    value=params.get('reforestation', 0.0),
                    step=0.5,
                    key="sim_reforestation"
                )
            
            with col2:
                sim_fuel = st.slider(
                    "Bahan Bakar (L/tahun)",
                    min_value=0.0,
                    max_value=params['fuel'] * 3,
                    value=params['fuel'],
                    step=100.0,
                    key="sim_fuel"
                )
                
                sim_electricity = st.slider(
                    "Listrik (kWh/tahun)",
                    min_value=0.0,
                    max_value=params['electricity'] * 3,
                    value=params['electricity'],
                    step=1000.0,
                    key="sim_electricity"
                )
            
            # Real-time calculation
            sim_results = calculate_comprehensive_carbon(
                ecosystem_type=params['ecosystem_type'],
                area=params['area'],
                dbh=params['dbh'],
                height=params['height'],
                deforestation_area=sim_deforestation,
                reforestation_area=sim_reforestation,
                fuel_consumption=sim_fuel,
                electricity_consumption=sim_electricity,
                waste_volume=params['waste'],
                permanence_years=params['permanence_years'],
                additionality=params['additionality'],
                carbon_price=params['carbon_price'],
                use_banjarnegara_model=params['use_banjarnegara']
            )
            
            st.markdown("---")
            st.markdown("### 📈 Hasil Simulasi")
            
            # Delta comparison
            col1, col2, col3 = st.columns(3)
            
            stock_delta = sim_results['carbon_stock']['total_stock'] - base_results['carbon_stock']['total_stock']
            emis_delta = sim_results['emissions']['total_emissions'] - base_results['emissions']['total_emissions']
            net_delta = sim_results['net_carbon']['current_net'] - base_results['net_carbon']['current_net']
            
            with col1:
                st.metric(
                    "Stok Karbon",
                    format_number(sim_results['carbon_stock']['total_stock'], 0, "tCO2e"),
                    delta=format_number(stock_delta, 0, "tCO2e"),
                    delta_color="normal"
                )
            
            with col2:
                st.metric(
                    "Emisi Operasional",
                    format_number(sim_results['emissions']['total_emissions'], 1, "tCO2e"),
                    delta=format_number(emis_delta, 1, "tCO2e"),
                    delta_color="inverse"
                )
            
            with col3:
                st.metric(
                    "Net Karbon",
                    format_number(sim_results['net_carbon']['current_net'], 0, "tCO2e"),
                    delta=format_number(net_delta, 0, "tCO2e"),
                    delta_color="normal"
                )
            
            # Interpretation
            if net_delta > 0:
                st.success(f"✅ Net karbon meningkat {format_number(abs(net_delta), 0, 'tCO2e')} dengan skenario ini!")
            elif net_delta < 0:
                st.error(f"❌ Net karbon menurun {format_number(abs(net_delta), 0, 'tCO2e')} dengan skenario ini!")
            else:
                st.info("ℹ️ Tidak ada perubahan net karbon")
    
    # ==================== TAB 5: BENCHMARK ====================
    with tabs[4]:
        st.header("📈 Perbandingan dengan Benchmark")
        
        if 'calculation_results' in st.session_state:
            results = st.session_state['calculation_results']
            params = st.session_state['input_params']
            
            st.markdown("### 📊 Data Kawasan Anda")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Luas", format_number(params['area'], 0, "ha"))
                st.metric("Stok Total", format_number(results['carbon_stock']['total_stock'], 0, "tCO2e"))
            
            with col2:
                per_ha = results['carbon_stock']['total_stock'] / params['area'] if params['area'] > 0 else 0
                st.metric("Stok per Hektar", format_number(per_ha, 1, "tCO2e/ha"))
                st.metric("Emisi Total", format_number(results['emissions']['total_emissions'], 1, "tCO2e"))
            
            with col3:
                st.metric("Net Karbon", format_number(results['net_carbon']['current_net'], 0, "tCO2e"))
                st.metric("Nilai Ekonomi", f"Rp {format_number(results['economic_value']['total_value_idr'], 0)}")
            
            st.markdown("---")
            st.markdown("### 🏆 Perbandingan dengan Kawasan Benchmark")
            
            # Benchmark data
            benchmark = BENCHMARK_AREAS["Cagar Alam Pringombo I"]
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 📍 Cagar Alam Pringombo I")
                st.write(f"**Lokasi:** {benchmark['location']}")
                st.write(f"**Luas:** {benchmark['area']} ha")
                st.write(f"**Tipe:** {benchmark['ecosystem_type']}")
                st.write(f"**Stok Karbon:** {benchmark['carbon_stock']} tCO2e/ha")
                st.write(f"**Total Stok:** {format_number(benchmark['total_stock'], 0, 'tCO2e')}")
                st.caption(f"Sumber: {benchmark['source']}")
            
            with col2:
                st.markdown("#### 📊 Analisis Perbandingan")
                
                # Compare per hectare
                your_per_ha = results['carbon_stock']['total_stock'] / params['area'] if params['area'] > 0 else 0
                benchmark_per_ha = benchmark['carbon_stock']
                
                diff_percent = ((your_per_ha - benchmark_per_ha) / benchmark_per_ha * 100) if benchmark_per_ha > 0 else 0
                
                if diff_percent > 0:
                    st.success(f"✅ Stok karbon Anda {diff_percent:.1f}% lebih tinggi dari benchmark!")
                elif diff_percent < -10:
                    st.warning(f"⚠️ Stok karbon Anda {abs(diff_percent):.1f}% lebih rendah dari benchmark")
                else:
                    st.info(f"ℹ️ Stok karbon Anda sebanding dengan benchmark (selisih {abs(diff_percent):.1f}%)")
                
                st.write(f"**Selisih:** {format_number(your_per_ha - benchmark_per_ha, 1, 'tCO2e/ha')}")
                
                # Potential
                if your_per_ha < benchmark_per_ha:
                    potential = (benchmark_per_ha - your_per_ha) * params['area']
                    st.write(f"**Potensi Peningkatan:** {format_number(potential, 0, 'tCO2e')}")
        else:
            st.warning("⚠️ Silakan hitung karbon terlebih dahulu di tab 'Kalkulator Karbon'")
    
    # ==================== TAB 6: EXPORT DATA ====================
    with tabs[5]:
        st.header("📥 Export Data")
        
        if 'calculation_results' not in st.session_state:
            st.warning("⚠️ Silakan hitung karbon terlebih dahulu di tab 'Kalkulator Karbon'")
        else:
            st.write("Download hasil perhitungan dalam berbagai format")
            
            results = st.session_state['calculation_results']
            params = st.session_state['input_params']
            
            col1, col2, col3 = st.columns(3)
            
            # CSV Export
            with col1:
                st.markdown("### 📄 CSV")
                st.write("Format tabel sederhana untuk Excel/spreadsheet")
                
                csv_data = export_to_csv(results, params)
                
                st.download_button(
                    label="📥 Download CSV",
                    data=csv_data,
                    file_name=f"carbon_calculation_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
                    mime="text/csv",
                    use_container_width=True
                )
            
            # Excel Export
            with col2:
                st.markdown("### 📊 Excel")
                st.write("Format Excel dengan multiple sheets")
                
                excel_buffer = export_to_excel(results, params)
                
                st.download_button(
                    label="📥 Download Excel",
                    data=excel_buffer,
                    file_name=f"carbon_calculation_{datetime.now().strftime('%Y%m%d_%H%M')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
            
            # PDF Export
            with col3:
                st.markdown("### 📑 PDF")
                st.write("Laporan lengkap dalam format PDF")
                
                pdf_bytes = export_to_pdf(results, params)
                
                st.download_button(
                    label="📥 Download PDF",
                    data=pdf_bytes,
                    file_name=f"carbon_report_{datetime.now().strftime('%Y%m%d_%H%M')}.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )
            
            st.markdown("---")
            st.info("💡 **Tips:** File CSV cocok untuk analisis lebih lanjut, Excel untuk presentasi data, "
                   "dan PDF untuk laporan resmi.")
    
    # ==================== FOOTER ====================
    st.markdown("---")
    st.markdown(
        f"""
        <div class="footer">
            <p><strong>Conservation Area Carbon Management Optimizer v{APP_VERSION}</strong></p>
            <p>Created by <strong>{APP_AUTHOR}</strong> (<a href="mailto:{APP_EMAIL}">{APP_EMAIL}</a>)</p>
            <p>Untuk perhitungan karbon kawasan konservasi Indonesia</p>
            <p style="font-size: 12px; margin-top: 10px;">
                Tools ini bertujuan meningkatkan manajemen karbon di kawasan konservasi Indonesia,<br>
                membantu pengelola optimasi emisi dan stok untuk keberlanjutan lingkungan, bursa karbon,<br>
                serta edukasi, kritik kebijakan, dan advokasi.
            </p>
            <p style="font-size: 11px; color: gray; margin-top: 15px;">
                © 2026 All Rights Reserved | Non Open-Source Software
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()

