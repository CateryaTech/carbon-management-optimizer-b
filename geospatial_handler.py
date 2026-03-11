"""
Geospatial Handler Module
Modul untuk pengelolaan data geospasial, peta, dan data satelit
Author: Ary HH
Email: {cateryatech@proton.me]
"""

import folium
from folium import plugins
import numpy as np
from config import *


class GeospatialHandler:
    """
    Handler untuk data geospasial kawasan konservasi
    """
    
    def __init__(self, coords=None):
        """
        Inisialisasi dengan koordinat kawasan
        
        Args:
            coords (dict): Dictionary dengan keys lat_min, lat_max, lon_min, lon_max
        """
        if coords is None:
            coords = DEFAULT_COORDS
        
        self.coords = coords
        self.center_lat = coords.get("center_lat", (coords["lat_min"] + coords["lat_max"]) / 2)
        self.center_lon = coords.get("center_lon", (coords["lon_min"] + coords["lon_max"]) / 2)
    
    def create_area_map(self, ndvi_value=DEFAULT_NDVI, area_name="Kawasan Konservasi"):
        """
        Buat peta interaktif kawasan dengan boundary dan NDVI
        
        Args:
            ndvi_value (float): Nilai NDVI untuk visualisasi vegetasi
            area_name (str): Nama kawasan
            
        Returns:
            folium.Map: Objek peta folium
        """
        # Buat base map
        m = folium.Map(
            location=[self.center_lat, self.center_lon],
            zoom_start=12,
            tiles="OpenStreetMap"
        )
        
        # Tambah layer satelit
        folium.TileLayer(
            tiles='https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}',
            attr='Esri',
            name='Satellite',
            overlay=False,
            control=True
        ).add_to(m)
        
        # Buat polygon boundary kawasan
        boundary_coords = [
            [self.coords["lat_min"], self.coords["lon_min"]],
            [self.coords["lat_min"], self.coords["lon_max"]],
            [self.coords["lat_max"], self.coords["lon_max"]],
            [self.coords["lat_max"], self.coords["lon_min"]]
        ]
        
        # Tentukan warna berdasarkan NDVI (hijau = sehat)
        ndvi_color = self._get_ndvi_color(ndvi_value)
        
        # Tambah polygon ke peta
        folium.Polygon(
            locations=boundary_coords,
            popup=f"{area_name}<br>NDVI: {ndvi_value:.2f}",
            tooltip=f"NDVI: {ndvi_value:.2f}",
            color=ndvi_color,
            fill=True,
            fillColor=ndvi_color,
            fillOpacity=0.4,
            weight=3
        ).add_to(m)
        
        # Tambah marker center
        folium.Marker(
            location=[self.center_lat, self.center_lon],
            popup=f"<b>{area_name}</b><br>Pusat Kawasan",
            icon=folium.Icon(color='green', icon='tree', prefix='fa')
        ).add_to(m)
        
        # Tambah layer control
        folium.LayerControl().add_to(m)
        
        # Tambah scale bar
        plugins.MeasureControl(position='bottomleft').add_to(m)
        
        return m
    
    def _get_ndvi_color(self, ndvi):
        """
        Helper untuk menentukan warna berdasarkan NDVI
        
        Args:
            ndvi (float): Nilai NDVI (0-1)
            
        Returns:
            str: Kode warna hex
        """
        if ndvi >= 0.6:
            return '#2E7D32'  # Hijau tua (sehat)
        elif ndvi >= 0.4:
            return '#66BB6A'  # Hijau sedang
        elif ndvi >= 0.2:
            return '#FFA726'  # Oranye (degradasi)
        else:
            return '#D32F2F'  # Merah (kritis)
    
    def validate_environmental_parameters(self, ph=DEFAULT_PH, temperature=DEFAULT_TEMPERATURE,
                                          humidity=DEFAULT_HUMIDITY, ndvi=DEFAULT_NDVI):
        """
        Validasi parameter kualitas lingkungan
        
        Args:
            ph (float): pH air
            temperature (float): Suhu (°C)
            humidity (float): Kelembaban (%)
            ndvi (float): NDVI value
            
        Returns:
            dict: Status validasi dengan warnings
        """
        warnings = []
        status = "Baik"
        
        # Validasi pH (optimal 6.5-7.5 untuk kebanyakan ekosistem)
        if ph < 6.0 or ph > 8.0:
            warnings.append(f"pH {ph} di luar rentang optimal (6.5-7.5)")
            status = "Perhatian"
        
        # Validasi suhu (optimal 25-30°C untuk tropis)
        if temperature < 20 or temperature > 35:
            warnings.append(f"Suhu {temperature}°C di luar rentang optimal (25-30°C)")
            status = "Perhatian"
        
        # Validasi kelembaban (optimal 70-90%)
        if humidity < 60 or humidity > 95:
            warnings.append(f"Kelembaban {humidity}% di luar rentang optimal (70-90%)")
            status = "Perhatian"
        
        # Validasi NDVI (>0.4 = vegetasi sehat)
        if ndvi < 0.4:
            warnings.append(f"NDVI {ndvi} menunjukkan vegetasi terdegradasi")
            status = "Kritis" if ndvi < 0.2 else "Perhatian"
        
        return {
            "status": status,
            "warnings": warnings,
            "all_ok": len(warnings) == 0,
            "parameters": {
                "ph": ph,
                "temperature": temperature,
                "humidity": humidity,
                "ndvi": ndvi
            }
        }
    
    def estimate_ndvi_from_ecosystem(self, ecosystem_type, degradation_level="low"):
        """
        Estimasi NDVI berdasarkan tipe ekosistem dan tingkat degradasi
        
        Args:
            ecosystem_type (str): Tipe ekosistem
            degradation_level (str): "low", "medium", "high"
            
        Returns:
            float: Estimasi NDVI
        """
        # Base NDVI per ekosistem
        base_ndvi = {
            "Hutan Primer": 0.8,
            "Mangrove": 0.75,
            "Gambut": 0.65,
            "Padang Lamun": 0.6
        }
        
        # Degradation penalty
        degradation_penalty = {
            "low": 0.0,
            "medium": 0.15,
            "high": 0.35
        }
        
        base = base_ndvi.get(ecosystem_type, DEFAULT_NDVI)
        penalty = degradation_penalty.get(degradation_level, 0.0)
        
        return max(0.1, base - penalty)  # Minimum 0.1
    
    def calculate_area_from_coords(self):
        """
        Hitung luas kawasan (ha) dari koordinat
        Menggunakan approximasi sederhana untuk area kecil
        
        Returns:
            float: Luas dalam hektar
        """
        # Konversi derajat ke km (approximasi)
        lat_diff = abs(self.coords["lat_max"] - self.coords["lat_min"])
        lon_diff = abs(self.coords["lon_max"] - self.coords["lon_min"])
        
        # 1 derajat lat ≈ 111 km, 1 derajat lon ≈ 111 km * cos(lat)
        lat_km = lat_diff * 111
        lon_km = lon_diff * 111 * np.cos(np.radians(self.center_lat))
        
        # Area dalam km²
        area_km2 = lat_km * lon_km
        
        # Konversi ke hektar (1 km² = 100 ha)
        area_ha = area_km2 * 100
        
        return area_ha
    
    def generate_satellite_data_placeholder(self, ndvi=DEFAULT_NDVI):
        """
        Generate placeholder untuk data satelit (untuk future API integration)
        
        Args:
            ndvi (float): NDVI value
            
        Returns:
            dict: Simulated satellite data
        """
        # Simulate data dari Lidar/Optical
        return {
            "ndvi": ndvi,
            "ndvi_interpretation": self._interpret_ndvi(ndvi),
            "data_source": "Manual Input (Future: Google Earth Engine API)",
            "acquisition_date": "2026-02-03",
            "cloud_cover": np.random.uniform(0, 20),  # %
            "spatial_resolution": "10m (Sentinel-2 equivalent)",
            "temporal_resolution": "5-day revisit",
            "uncertainty": SATELLITE_DATA_UNCERTAINTY,
            "api_ready": False  # Set True when API integrated
        }
    
    def _interpret_ndvi(self, ndvi):
        """Helper untuk interpretasi NDVI"""
        if ndvi >= 0.6:
            return "Vegetasi Sangat Sehat"
        elif ndvi >= 0.4:
            return "Vegetasi Sehat"
        elif ndvi >= 0.2:
            return "Vegetasi Terdegradasi"
        else:
            return "Vegetasi Kritis/Tanah Terbuka"


class BanjarnegaGeoHandler(GeospatialHandler):
    """
    Handler geospasial spesifik untuk kawasan Banjarnegara
    """
    
    def __init__(self):
        super().__init__(coords=DEFAULT_COORDS)
        self.banjarnegara_data = BANJARNEGARA_DATA["cagar_alam_pringombo"]
    
    def create_pringombo_map(self, show_zones=True):
        """
        Buat peta khusus Cagar Alam Pringombo dengan zona manajemen
        
        Args:
            show_zones (bool): Tampilkan zona manajemen
            
        Returns:
            folium.Map: Peta Pringombo
        """
        # Buat base map
        m = self.create_area_map(
            ndvi_value=0.75,
            area_name="Cagar Alam Pringombo I, Banjarnegara"
        )
        
        if show_zones:
            # Tambah zona manajemen
            zones = self.banjarnegara_data["management_zone"]
            
            # Simplified zone visualization (concentric rectangles)
            # Zona Inti (center, 70%)
            core_size = 0.7
            self._add_zone_rectangle(
                m, "Zona Inti", core_size, '#1B5E20', zones['core']
            )
            
            # Zona Pemanfaatan (middle, 20%)
            util_size = 0.9
            self._add_zone_rectangle(
                m, "Zona Pemanfaatan", util_size, '#F57F17', zones['utilization']
            )
            
            # Zona Rehabilitasi (outer, 10%)
            rehab_size = 1.0
            self._add_zone_rectangle(
                m, "Zona Rehabilitasi", rehab_size, '#BF360C', zones['rehabilitation']
            )
        
        # Tambah info elevasi
        folium.Marker(
            location=[self.center_lat + 0.02, self.center_lon],
            popup=f"Elevasi: {self.banjarnegara_data['elevation_range'][0]}-"
                  f"{self.banjarnegara_data['elevation_range'][1]} mdpl",
            icon=folium.Icon(color='blue', icon='mountain', prefix='fa')
        ).add_to(m)
        
        return m
    
    def _add_zone_rectangle(self, map_obj, zone_name, size_factor, color, area_ratio):
        """Helper untuk tambah zona ke peta"""
        lat_range = abs(self.coords["lat_max"] - self.coords["lat_min"])
        lon_range = abs(self.coords["lon_max"] - self.coords["lon_min"])
        
        lat_offset = lat_range * (1 - size_factor) / 2
        lon_offset = lon_range * (1 - size_factor) / 2
        
        zone_coords = [
            [self.coords["lat_min"] + lat_offset, self.coords["lon_min"] + lon_offset],
            [self.coords["lat_min"] + lat_offset, self.coords["lon_max"] - lon_offset],
            [self.coords["lat_max"] - lat_offset, self.coords["lon_max"] - lon_offset],
            [self.coords["lat_max"] - lat_offset, self.coords["lon_min"] + lon_offset]
        ]
        
        folium.Polygon(
            locations=zone_coords,
            popup=f"<b>{zone_name}</b><br>{area_ratio*100:.0f}% dari total area",
            tooltip=zone_name,
            color=color,
            fill=True,
            fillColor=color,
            fillOpacity=0.3,
            weight=2,
            dashArray='5, 5'
        ).add_to(map_obj)
    
    def get_elevation_profile(self):
        """
        Get profil elevasi untuk Banjarnegara
        
        Returns:
            dict: Data elevasi
        """
        elevation_range = self.banjarnegara_data["elevation_range"]
        
        return {
            "min_elevation": elevation_range[0],
            "max_elevation": elevation_range[1],
            "elevation_diff": elevation_range[1] - elevation_range[0],
            "mean_elevation": np.mean(elevation_range),
            "classification": self._classify_elevation(np.mean(elevation_range))
        }
    
    def _classify_elevation(self, elevation):
        """Klasifikasi elevasi"""
        if elevation < 500:
            return "Dataran Rendah"
        elif elevation < 1000:
            return "Dataran Tinggi"
        elif elevation < 1500:
            return "Pegunungan Rendah"
        else:
            return "Pegunungan Tinggi"
    
    def get_species_info(self):
        """
        Get info spesies utama Banjarnegara
        
        Returns:
            dict: Info spesies
        """
        species = self.banjarnegara_data["main_species"]
        
        # Carbon storage potential per species (rough estimates)
        species_carbon = {
            "Pinus merkusii": {"storage": "Tinggi", "tCO2_per_tree": 0.8},
            "Altingia excelsa": {"storage": "Sangat Tinggi", "tCO2_per_tree": 1.2},
            "Schima wallichii": {"storage": "Tinggi", "tCO2_per_tree": 0.9}
        }
        
        return {
            "main_species": species,
            "carbon_potential": species_carbon,
            "total_species_count": len(species)
        }


def create_conservation_map(coords=None, ecosystem_type="Hutan Primer",
                           ndvi=DEFAULT_NDVI, area_name="Kawasan Konservasi",
                           use_banjarnegara=False):
    """
    Fungsi wrapper untuk membuat peta konservasi
    
    Args:
        coords (dict): Koordinat kawasan
        ecosystem_type (str): Tipe ekosistem
        ndvi (float): Nilai NDVI
        area_name (str): Nama kawasan
        use_banjarnegara (bool): Gunakan model Banjarnegara
        
    Returns:
        folium.Map: Objek peta
    """
    if use_banjarnegara:
        handler = BanjarnegaGeoHandler()
        return handler.create_pringombo_map(show_zones=True)
    else:
        handler = GeospatialHandler(coords)
        return handler.create_area_map(ndvi, area_name)
