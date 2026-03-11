"""
Carbon Calculator Module
Modul untuk perhitungan stok karbon, emisi, dan nilai ekonomi
Author: Ary HH
Email: [cateryatech@proton.me]
"""

import numpy as np
from config import *


class CarbonCalculator:
    """
    Kelas utama untuk perhitungan karbon kawasan konservasi
    """
    
    def __init__(self, ecosystem_type="Hutan Primer"):
        """
        Inisialisasi calculator dengan tipe ekosistem
        
        Args:
            ecosystem_type (str): Tipe ekosistem dari ECOSYSTEM_TYPES
        """
        self.ecosystem_type = ecosystem_type
        self.ecosystem_params = ECOSYSTEM_TYPES[ecosystem_type]
        
    def calculate_agb(self, dbh=DEFAULT_DBH, height=DEFAULT_TREE_HEIGHT, 
                      area=DEFAULT_AREA, density=None):
        """
        Hitung Above Ground Biomass (AGB) menggunakan formula allometrik
        
        Formula: AGB = 0.5 * ρ * (π * (DBH/2)² * H) * area
        
        Args:
            dbh (float): Diameter setinggi dada (cm)
            height (float): Tinggi pohon (m)
            area (float): Luas kawasan (ha)
            density (float): Densitas kayu (g/cm³), default dari ekosistem
            
        Returns:
            float: AGB dalam ton
        """
        if density is None:
            density = self.ecosystem_params["biomass_density"]
        
        # Konversi DBH dari cm ke m
        dbh_m = dbh / 100
        
        # Volume per pohon (m³)
        volume_per_tree = np.pi * (dbh_m / 2) ** 2 * height
        
        # Biomassa per pohon (ton), density dalam g/cm³ = ton/m³
        biomass_per_tree = 0.5 * density * volume_per_tree
        
        # Total AGB (ton) - asumsi densitas pohon proporsional dengan area
        # Faktor pengali untuk skala area (estimasi)
        tree_density_factor = area * 50  # ~50 pohon/ha (estimasi konservatif)
        total_agb = biomass_per_tree * tree_density_factor
        
        return total_agb
    
    def calculate_bgb(self, agb):
        """
        Hitung Below Ground Biomass (BGB)
        
        Formula: BGB = AGB * bgb_ratio
        
        Args:
            agb (float): Above Ground Biomass (ton)
            
        Returns:
            float: BGB dalam ton
        """
        bgb_ratio = self.ecosystem_params["bgb_ratio"]
        return agb * bgb_ratio
    
    def calculate_soc(self, area=DEFAULT_AREA, soc_density=None):
        """
        Hitung Soil Organic Carbon (SOC)
        
        Args:
            area (float): Luas kawasan (ha)
            soc_density (float): Densitas SOC (tC/ha), default dari ekosistem
            
        Returns:
            float: SOC dalam ton C
        """
        if soc_density is None:
            soc_density = self.ecosystem_params["soc_default"]
        
        return soc_density * area
    
    def calculate_lucc_impact(self, deforestation_area=0, reforestation_area=0):
        """
        Hitung dampak Land Use Change (LUCC) terhadap stok karbon
        
        Args:
            deforestation_area (float): Luas deforestasi (ha/tahun)
            reforestation_area (float): Luas reforestasi (ha/tahun)
            
        Returns:
            dict: Dampak LUCC dengan keys 'loss' dan 'gain' (tCO2e/tahun)
        """
        loss = deforestation_area * DEFORESTATION_EMISSION
        gain = reforestation_area * self.ecosystem_params["sequestration_rate"]
        
        return {
            "loss": loss,
            "gain": gain,
            "net": gain - loss
        }
    
    def calculate_total_carbon_stock(self, dbh=DEFAULT_DBH, height=DEFAULT_TREE_HEIGHT,
                                     area=DEFAULT_AREA, deforestation_area=0,
                                     reforestation_area=0):
        """
        Hitung total stok karbon kawasan
        
        Returns:
            dict: Breakdown stok karbon dengan uncertainty
        """
        # Hitung komponen biomassa
        agb = self.calculate_agb(dbh, height, area)
        bgb = self.calculate_bgb(agb)
        soc = self.calculate_soc(area)
        
        # Konversi biomassa ke karbon (tC)
        agb_carbon = agb * CARBON_FRACTION
        bgb_carbon = bgb * CARBON_FRACTION
        
        # Total karbon (tC)
        total_carbon_tC = agb_carbon + bgb_carbon + soc
        
        # Konversi ke CO2e
        total_stock_tCO2e = total_carbon_tC * CO2_TO_C_RATIO
        
        # Dampak LUCC
        lucc_impact = self.calculate_lucc_impact(deforestation_area, reforestation_area)
        
        # Adjust stok dengan LUCC
        adjusted_stock = total_stock_tCO2e + lucc_impact["net"]
        
        # Uncertainty calculation (±10%)
        uncertainty = adjusted_stock * DEFAULT_UNCERTAINTY
        
        return {
            "agb_carbon": agb_carbon * CO2_TO_C_RATIO,
            "bgb_carbon": bgb_carbon * CO2_TO_C_RATIO,
            "soc_carbon": soc * CO2_TO_C_RATIO,
            "total_stock": adjusted_stock,
            "lucc_loss": lucc_impact["loss"],
            "lucc_gain": lucc_impact["gain"],
            "uncertainty": uncertainty,
            "confidence_interval": (adjusted_stock - uncertainty, adjusted_stock + uncertainty)
        }
    
    def calculate_sequestration_rate(self, area=DEFAULT_AREA, degradation_factor=0):
        """
        Hitung laju penyerapan karbon tahunan
        
        Args:
            area (float): Luas kawasan (ha)
            degradation_factor (float): Faktor degradasi 0-1 (0=tidak ada degradasi)
            
        Returns:
            dict: Laju penyerapan dengan uncertainty
        """
        base_rate = self.ecosystem_params["sequestration_rate"]
        annual_sequestration = base_rate * area * (1 - degradation_factor)
        
        # Uncertainty untuk penyerapan
        uncertainty = annual_sequestration * DEFAULT_UNCERTAINTY
        
        return {
            "annual_rate": annual_sequestration,
            "uncertainty": uncertainty,
            "confidence_interval": (annual_sequestration - uncertainty, 
                                   annual_sequestration + uncertainty)
        }
    
    def calculate_scope1_emissions(self, fuel_consumption=DEFAULT_FUEL_CONSUMPTION):
        """
        Hitung emisi Scope 1 (pembakaran bahan bakar langsung)
        
        Args:
            fuel_consumption (float): Konsumsi bahan bakar (L/tahun)
            
        Returns:
            float: Emisi Scope 1 (tCO2e/tahun)
        """
        return (fuel_consumption * FUEL_EMISSION_FACTOR) / 1000  # konversi kg ke ton
    
    def calculate_scope2_emissions(self, electricity_consumption=DEFAULT_ELECTRICITY):
        """
        Hitung emisi Scope 2 (konsumsi listrik)
        
        Args:
            electricity_consumption (float): Konsumsi listrik (kWh/tahun)
            
        Returns:
            float: Emisi Scope 2 (tCO2e/tahun)
        """
        return (electricity_consumption * ELECTRICITY_EMISSION_FACTOR) / 1000
    
    def calculate_scope3_emissions(self, waste_volume=DEFAULT_WASTE_VOLUME,
                                   scope1_scope2_total=0):
        """
        Hitung emisi Scope 3 (emisi tidak langsung)
        
        Args:
            waste_volume (float): Volume sampah (ton/tahun)
            scope1_scope2_total (float): Total Scope 1+2 untuk hitung rantai pasok
            
        Returns:
            dict: Breakdown emisi Scope 3
        """
        waste_emissions = waste_volume * WASTE_EMISSION_FACTOR
        supply_chain_emissions = scope1_scope2_total * SUPPLY_CHAIN_RATIO
        
        total_scope3 = waste_emissions + supply_chain_emissions
        
        return {
            "waste": waste_emissions,
            "supply_chain": supply_chain_emissions,
            "total": total_scope3
        }
    
    def calculate_operational_emissions(self, fuel_consumption=DEFAULT_FUEL_CONSUMPTION,
                                       electricity_consumption=DEFAULT_ELECTRICITY,
                                       waste_volume=DEFAULT_WASTE_VOLUME):
        """
        Hitung total emisi operasional (Scope 1, 2, 3)
        
        Returns:
            dict: Breakdown emisi per scope
        """
        scope1 = self.calculate_scope1_emissions(fuel_consumption)
        scope2 = self.calculate_scope2_emissions(electricity_consumption)
        
        scope1_scope2_total = scope1 + scope2
        scope3_breakdown = self.calculate_scope3_emissions(waste_volume, scope1_scope2_total)
        
        total_emissions = scope1 + scope2 + scope3_breakdown["total"]
        
        # Uncertainty untuk emisi operasional
        uncertainty = total_emissions * (DEFAULT_UNCERTAINTY / 2)  # emisi lebih pasti
        
        return {
            "scope1": scope1,
            "scope2": scope2,
            "scope3": scope3_breakdown["total"],
            "scope3_breakdown": scope3_breakdown,
            "total_emissions": total_emissions,
            "uncertainty": uncertainty,
            "confidence_interval": (total_emissions - uncertainty, total_emissions + uncertainty)
        }
    
    def calculate_net_carbon(self, carbon_stock, sequestration, emissions):
        """
        Hitung net karbon (stok + penyerapan - emisi)
        
        Args:
            carbon_stock (float): Total stok karbon (tCO2e)
            sequestration (float): Penyerapan tahunan (tCO2e/tahun)
            emissions (float): Emisi tahunan (tCO2e/tahun)
            
        Returns:
            dict: Net carbon dengan proyeksi multi-tahun
        """
        annual_net = sequestration - emissions
        net_carbon = carbon_stock + annual_net
        
        # Proyeksi 5, 10, 20 tahun
        projections = {
            5: carbon_stock + (annual_net * 5),
            10: carbon_stock + (annual_net * 10),
            20: carbon_stock + (annual_net * 20)
        }
        
        return {
            "current_net": net_carbon,
            "annual_change": annual_net,
            "projections": projections,
            "is_net_positive": annual_net > 0
        }
    
    def calculate_economic_value(self, net_carbon, carbon_price=DEFAULT_CARBON_PRICE):
        """
        Hitung nilai ekonomi karbon untuk bursa karbon
        
        Args:
            net_carbon (float): Net carbon (tCO2e)
            carbon_price (float): Harga per tCO2e (Rupiah)
            
        Returns:
            dict: Nilai ekonomi dengan breakdown
        """
        total_value = net_carbon * carbon_price
        
        return {
            "total_value_idr": total_value,
            "price_per_tco2e": carbon_price,
            "tradeable_carbon": max(0, net_carbon)  # hanya positif yang bisa dijual
        }
    
    def verify_srn_eligibility(self, permanence_years=DEFAULT_PERMANENCE_YEARS,
                              additionality=DEFAULT_ADDITIONALITY,
                              net_carbon=0):
        """
        Verifikasi kelayakan untuk Sistem Registrasi Nasional (SRN)
        
        Args:
            permanence_years (int): Durasi proyek (tahun)
            additionality (bool): Apakah proyek memiliki additionality
            net_carbon (float): Net carbon (tCO2e)
            
        Returns:
            dict: Status verifikasi dan persyaratan
        """
        is_permanent = permanence_years >= MIN_PERMANENCE_YEARS
        is_additional = additionality
        is_positive = net_carbon > 0
        
        eligible = is_permanent and is_additional and is_positive
        
        issues = []
        if not is_permanent:
            issues.append(f"Durasi proyek minimal {MIN_PERMANENCE_YEARS} tahun")
        if not is_additional:
            issues.append("Proyek harus memiliki additionality (bukan business as usual)")
        if not is_positive:
            issues.append("Net karbon harus positif")
        
        return {
            "eligible": eligible,
            "permanence_ok": is_permanent,
            "additionality_ok": is_additional,
            "positive_carbon_ok": is_positive,
            "issues": issues
        }
    
    def generate_comparisons(self, carbon_amount):
        """
        Generate perbandingan visual untuk carbon amount
        
        Args:
            carbon_amount (float): Jumlah karbon (tCO2e)
            
        Returns:
            dict: Berbagai perbandingan
        """
        return {
            "trees_planted": carbon_amount / TREE_EQUIVALENT,
            "cars_annual": carbon_amount / CAR_EQUIVALENT,
            "households_annual": carbon_amount / HOUSEHOLD_EQUIVALENT
        }


class BanjarnegaraCarbonModel(CarbonCalculator):
    """
    Model karbon spesifik untuk kawasan Banjarnegara
    Extends CarbonCalculator dengan data lokal dari KSDAE
    """
    
    def __init__(self):
        super().__init__(ecosystem_type="Hutan Primer")
        self.banjarnegara_data = BANJARNEGARA_DATA["cagar_alam_pringombo"]
    
    def calculate_pringombo_carbon_stock(self, area=None, use_benchmark=True):
        """
        Hitung stok karbon untuk Cagar Alam Pringombo I
        
        Args:
            area (float): Luas kawasan (ha), None untuk use default range
            use_benchmark (bool): Gunakan data benchmark dari KSDAE
            
        Returns:
            dict: Stok karbon dengan perbandingan benchmark
        """
        if area is None:
            area = self.banjarnegara_data["area_range"][0]  # 58 ha default
        
        if use_benchmark:
            # Gunakan data benchmark langsung
            avg_stock = self.banjarnegara_data["avg_carbon_stock"]
            total_stock = avg_stock * area
            
            return {
                "total_stock": total_stock,
                "per_hectare": avg_stock,
                "area": area,
                "source": "KSDAE Benchmark Data",
                "uncertainty": total_stock * DEFAULT_UNCERTAINTY
            }
        else:
            # Hitung menggunakan formula standar
            return self.calculate_total_carbon_stock(area=area)
    
    def calculate_zone_allocation(self, total_area=58):
        """
        Hitung alokasi zona untuk manajemen kawasan Banjarnegara
        
        Args:
            total_area (float): Total luas kawasan (ha)
            
        Returns:
            dict: Alokasi per zona
        """
        zones = self.banjarnegara_data["management_zone"]
        
        allocation = {}
        for zone, ratio in zones.items():
            allocation[zone] = {
                "area": total_area * ratio,
                "ratio": ratio,
                "expected_stock": total_area * ratio * 
                                 self.banjarnegara_data["avg_carbon_stock"]
            }
        
        return allocation
    
    def assess_threats_impact(self, threat_level="medium"):
        """
        Estimasi dampak ancaman terhadap stok karbon
        
        Args:
            threat_level (str): "low", "medium", "high"
            
        Returns:
            dict: Estimasi degradasi dan rekomendasi
        """
        threat_factors = {
            "low": 0.05,  # 5% degradasi
            "medium": 0.15,  # 15% degradasi
            "high": 0.30  # 30% degradasi
        }
        
        degradation_factor = threat_factors.get(threat_level, 0.15)
        
        threats = self.banjarnegara_data["threats"]
        
        return {
            "degradation_factor": degradation_factor,
            "main_threats": threats,
            "recommended_actions": self._get_threat_mitigation(threat_level)
        }
    
    def _get_threat_mitigation(self, threat_level):
        """Helper untuk rekomendasi mitigasi ancaman"""
        recommendations = {
            "low": [
                "Pertahankan patroli rutin",
                "Monitoring vegetasi berkala",
                "Sosialisasi masyarakat sekitar"
            ],
            "medium": [
                "Tingkatkan frekuensi patroli",
                "Instalasi early warning system kebakaran",
                "Program pemberdayaan masyarakat",
                "Restorasi area terdegradasi minimal 5 ha"
            ],
            "high": [
                "Patroli intensif dengan teknologi GPS tracking",
                "Segera restorasi area kritis 10+ ha",
                "Kerjasama penegakan hukum untuk illegal logging",
                "Buffer zone management",
                "Community-based conservation program"
            ]
        }
        
        return recommendations.get(threat_level, recommendations["medium"])


def calculate_comprehensive_carbon(
    ecosystem_type="Hutan Primer",
    area=DEFAULT_AREA,
    dbh=DEFAULT_DBH,
    height=DEFAULT_TREE_HEIGHT,
    deforestation_area=0,
    reforestation_area=0,
    fuel_consumption=DEFAULT_FUEL_CONSUMPTION,
    electricity_consumption=DEFAULT_ELECTRICITY,
    waste_volume=DEFAULT_WASTE_VOLUME,
    permanence_years=DEFAULT_PERMANENCE_YEARS,
    additionality=DEFAULT_ADDITIONALITY,
    carbon_price=DEFAULT_CARBON_PRICE,
    use_banjarnegara_model=False
):
    """
    Fungsi wrapper untuk perhitungan karbon komprehensif
    
    Returns:
        dict: Hasil perhitungan lengkap dengan semua metrik
    """
    # Pilih model
    if use_banjarnegara_model:
        calculator = BanjarnegaraCarbonModel()
        stock_result = calculator.calculate_pringombo_carbon_stock(area=area)
    else:
        calculator = CarbonCalculator(ecosystem_type)
        stock_result = calculator.calculate_total_carbon_stock(
            dbh, height, area, deforestation_area, reforestation_area
        )
    
    # Hitung penyerapan
    degradation = deforestation_area / (area + 0.001) if area > 0 else 0  # hindari div by zero
    sequestration_result = calculator.calculate_sequestration_rate(area, degradation)
    
    # Hitung emisi operasional
    emissions_result = calculator.calculate_operational_emissions(
        fuel_consumption, electricity_consumption, waste_volume
    )
    
    # Net karbon
    net_carbon_result = calculator.calculate_net_carbon(
        stock_result["total_stock"],
        sequestration_result["annual_rate"],
        emissions_result["total_emissions"]
    )
    
    # Nilai ekonomi
    economic_value = calculator.calculate_economic_value(
        net_carbon_result["current_net"], carbon_price
    )
    
    # Verifikasi SRN
    srn_verification = calculator.verify_srn_eligibility(
        permanence_years, additionality, net_carbon_result["current_net"]
    )
    
    # Perbandingan
    comparisons = calculator.generate_comparisons(stock_result["total_stock"])
    
    return {
        "carbon_stock": stock_result,
        "sequestration": sequestration_result,
        "emissions": emissions_result,
        "net_carbon": net_carbon_result,
        "economic_value": economic_value,
        "srn_verification": srn_verification,
        "comparisons": comparisons,
        "ecosystem_type": ecosystem_type
    }
