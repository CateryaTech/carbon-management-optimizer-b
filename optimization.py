"""
Optimization Module
Modul untuk optimasi alokasi zonasi dan manajemen karbon
Author: Ary HH
Email: [cateryatech@proton.me]
"""

from pulp import *
import numpy as np
from config import *


class CarbonOptimizer:
    """
    Kelas untuk optimasi manajemen karbon kawasan konservasi
    """
    
    def __init__(self, ecosystem_type="Hutan Primer"):
        """
        Inisialisasi optimizer
        
        Args:
            ecosystem_type (str): Tipe ekosistem
        """
        self.ecosystem_type = ecosystem_type
        self.ecosystem_params = ECOSYSTEM_TYPES[ecosystem_type]
    
    def optimize_zone_allocation(self, total_area=DEFAULT_AREA,
                                 max_emissions=MAX_OPERATIONAL_EMISSION,
                                 min_carbon_stock=MIN_CARBON_STOCK):
        """
        Optimasi alokasi zona untuk maksimalkan net karbon
        
        Args:
            total_area (float): Total luas kawasan (ha)
            max_emissions (float): Maksimal emisi operasional (tCO2e/tahun)
            min_carbon_stock (float): Minimal stok karbon (tCO2e)
            
        Returns:
            dict: Hasil optimasi dengan alokasi optimal
        """
        # Buat problem
        prob = LpProblem("Carbon_Zone_Optimization", LpMaximize)
        
        # Variables: proporsi area untuk setiap zona (0-1)
        zone_core = LpVariable("Zone_Core", 0, 1)  # Zona Inti
        zone_util = LpVariable("Zone_Utilization", 0, 1)  # Zona Pemanfaatan
        zone_rehab = LpVariable("Zone_Rehabilitation", 0, 1)  # Zona Rehabilitasi
        
        # Parameter per zona
        # Zona Inti: carbon stock tinggi, emisi rendah
        core_carbon_rate = self.ecosystem_params["sequestration_rate"] * 1.2
        core_emission_rate = 0.5  # tCO2e/ha/tahun (minimal activity)
        
        # Zona Pemanfaatan: carbon stock sedang, emisi sedang
        util_carbon_rate = self.ecosystem_params["sequestration_rate"] * 0.8
        util_emission_rate = 2.0  # tCO2e/ha/tahun (wisata, penelitian)
        
        # Zona Rehabilitasi: carbon stock rendah awal, emisi tinggi
        rehab_carbon_rate = self.ecosystem_params["sequestration_rate"] * 0.5
        rehab_emission_rate = 3.0  # tCO2e/ha/tahun (kegiatan rehabilitasi)
        
        # Objective function: Maksimalkan net carbon
        net_carbon = (
            zone_core * total_area * (core_carbon_rate - core_emission_rate) +
            zone_util * total_area * (util_carbon_rate - util_emission_rate) +
            zone_rehab * total_area * (rehab_carbon_rate - rehab_emission_rate)
        )
        
        prob += net_carbon, "Maximize_Net_Carbon"
        
        # Constraints
        # 1. Total proporsi = 1 (100%)
        prob += zone_core + zone_util + zone_rehab == 1, "Total_Area_Constraint"
        
        # 2. Zona inti minimal 50% (untuk konservasi)
        prob += zone_core >= 0.5, "Minimum_Core_Zone"
        
        # 3. Total emisi tidak melebihi batas
        total_emissions = (
            zone_core * total_area * core_emission_rate +
            zone_util * total_area * util_emission_rate +
            zone_rehab * total_area * rehab_emission_rate
        )
        prob += total_emissions <= max_emissions, "Emission_Constraint"
        
        # 4. Minimal carbon stock (estimasi)
        total_stock = (
            zone_core * total_area * self.ecosystem_params["carbon_carrying_capacity"] * 0.9 +
            zone_util * total_area * self.ecosystem_params["carbon_carrying_capacity"] * 0.7 +
            zone_rehab * total_area * self.ecosystem_params["carbon_carrying_capacity"] * 0.4
        )
        prob += total_stock >= min_carbon_stock, "Stock_Constraint"
        
        # Solve
        prob.solve(PULP_CBC_CMD(msg=0))
        
        # Extract results
        if LpStatus[prob.status] == 'Optimal':
            optimal_allocation = {
                "zone_core": value(zone_core),
                "zone_utilization": value(zone_util),
                "zone_rehabilitation": value(zone_rehab),
                "optimal_net_carbon": value(prob.objective),
                "status": "Optimal",
                "total_area": total_area
            }
            
            # Calculate detailed metrics
            optimal_allocation["area_breakdown"] = {
                "core_area": value(zone_core) * total_area,
                "utilization_area": value(zone_util) * total_area,
                "rehabilitation_area": value(zone_rehab) * total_area
            }
            
            optimal_allocation["carbon_breakdown"] = {
                "core_carbon": value(zone_core) * total_area * core_carbon_rate,
                "util_carbon": value(zone_util) * total_area * util_carbon_rate,
                "rehab_carbon": value(zone_rehab) * total_area * rehab_carbon_rate
            }
            
            optimal_allocation["emission_breakdown"] = {
                "core_emission": value(zone_core) * total_area * core_emission_rate,
                "util_emission": value(zone_util) * total_area * util_emission_rate,
                "rehab_emission": value(zone_rehab) * total_area * rehab_emission_rate
            }
            
            return optimal_allocation
        else:
            return {
                "status": "Infeasible",
                "message": "Tidak ada solusi optimal dengan constraint yang diberikan"
            }
    
    def optimize_emission_reduction(self, current_scope1=0, current_scope2=0,
                                    current_scope3=0, target_reduction=0.3):
        """
        Optimasi strategi pengurangan emisi
        
        Args:
            current_scope1 (float): Emisi Scope 1 saat ini (tCO2e/tahun)
            current_scope2 (float): Emisi Scope 2 saat ini (tCO2e/tahun)
            current_scope3 (float): Emisi Scope 3 saat ini (tCO2e/tahun)
            target_reduction (float): Target pengurangan (proporsi 0-1)
            
        Returns:
            dict: Rekomendasi pengurangan emisi
        """
        total_current = current_scope1 + current_scope2 + current_scope3
        target_total = total_current * (1 - target_reduction)
        
        # Strategi pengurangan berdasarkan cost-effectiveness
        strategies = []
        
        # Scope 1: Ganti kendaraan fosil ke listrik
        if current_scope1 > 0:
            ev_reduction = current_scope1 * 0.7  # 70% pengurangan
            ev_cost = 150000000  # Rp 150 juta (estimasi)
            strategies.append({
                "scope": "Scope 1",
                "strategy": "Konversi kendaraan ke listrik/hybrid",
                "reduction_tco2e": ev_reduction,
                "cost_idr": ev_cost,
                "cost_per_tco2e": ev_cost / ev_reduction if ev_reduction > 0 else 0,
                "priority": 1
            })
        
        # Scope 2: Solar panel
        if current_scope2 > 0:
            solar_reduction = current_scope2 * 0.6  # 60% pengurangan
            solar_cost = 50000000  # Rp 50 juta
            strategies.append({
                "scope": "Scope 2",
                "strategy": "Instalasi solar panel",
                "reduction_tco2e": solar_reduction,
                "cost_idr": solar_cost,
                "cost_per_tco2e": solar_cost / solar_reduction if solar_reduction > 0 else 0,
                "priority": 2
            })
        
        # Scope 3: Waste management
        if current_scope3 > 0:
            waste_reduction = current_scope3 * 0.4  # 40% pengurangan
            waste_cost = 10000000  # Rp 10 juta
            strategies.append({
                "scope": "Scope 3",
                "strategy": "Composting & waste reduction program",
                "reduction_tco2e": waste_reduction,
                "cost_idr": waste_cost,
                "cost_per_tco2e": waste_cost / waste_reduction if waste_reduction > 0 else 0,
                "priority": 3
            })
        
        # Sort by cost-effectiveness
        strategies.sort(key=lambda x: x["cost_per_tco2e"])
        
        # Calculate cumulative reduction
        cumulative_reduction = 0
        recommended_strategies = []
        
        for strategy in strategies:
            cumulative_reduction += strategy["reduction_tco2e"]
            recommended_strategies.append(strategy)
            
            if cumulative_reduction >= (total_current * target_reduction):
                break
        
        return {
            "current_emissions": total_current,
            "target_emissions": target_total,
            "target_reduction_tco2e": total_current * target_reduction,
            "recommended_strategies": recommended_strategies,
            "total_investment_needed": sum(s["cost_idr"] for s in recommended_strategies),
            "achievable_reduction": cumulative_reduction,
            "meets_target": cumulative_reduction >= (total_current * target_reduction)
        }
    
    def suggest_reforestation_plan(self, current_stock=0, target_stock=0,
                                   available_area=0, years=10):
        """
        Saran rencana reforestasi untuk mencapai target stok
        
        Args:
            current_stock (float): Stok karbon saat ini (tCO2e)
            target_stock (float): Target stok karbon (tCO2e)
            available_area (float): Luas tersedia untuk reforestasi (ha)
            years (int): Jangka waktu (tahun)
            
        Returns:
            dict: Rencana reforestasi
        """
        stock_gap = target_stock - current_stock
        
        if stock_gap <= 0:
            return {
                "needed": False,
                "message": "Stok karbon sudah mencapai atau melebihi target"
            }
        
        # Hitung kebutuhan area reforestasi
        sequestration_rate = self.ecosystem_params["sequestration_rate"]
        annual_sequestration_per_ha = sequestration_rate
        
        # Area needed untuk close the gap dalam waktu yang ditentukan
        area_needed = stock_gap / (annual_sequestration_per_ha * years)
        
        if area_needed > available_area:
            # Adjust timeline
            adjusted_years = stock_gap / (annual_sequestration_per_ha * available_area)
            
            return {
                "needed": True,
                "stock_gap": stock_gap,
                "area_needed": area_needed,
                "available_area": available_area,
                "feasible_with_available_area": False,
                "recommendation": f"Untuk mencapai target dengan area tersedia ({available_area} ha), "
                                 f"diperlukan waktu {adjusted_years:.1f} tahun",
                "adjusted_years": adjusted_years,
                "annual_planting": available_area,
                "total_cost_estimate": available_area * 20000000  # Rp 20 juta/ha
            }
        else:
            return {
                "needed": True,
                "stock_gap": stock_gap,
                "area_needed": area_needed,
                "available_area": available_area,
                "feasible_with_available_area": True,
                "recommendation": f"Reforestasi {area_needed:.1f} ha dalam {years} tahun "
                                 f"akan menutup gap stok karbon",
                "annual_planting": area_needed / years,
                "total_cost_estimate": area_needed * 20000000,
                "annual_cost": (area_needed / years) * 20000000
            }


class BanjarnegaraCarbonOptimizer(CarbonOptimizer):
    """
    Optimizer spesifik untuk kawasan Banjarnegara
    """
    
    def __init__(self):
        super().__init__(ecosystem_type="Hutan Primer")
        self.banjarnegara_data = BANJARNEGARA_DATA["cagar_alam_pringombo"]
    
    def optimize_pringombo_management(self, current_area=58,
                                      threat_level="medium"):
        """
        Optimasi manajemen spesifik Cagar Alam Pringombo
        
        Args:
            current_area (float): Luas kawasan saat ini (ha)
            threat_level (str): Tingkat ancaman
            
        Returns:
            dict: Rencana manajemen optimal
        """
        # Base optimization
        base_optimization = self.optimize_zone_allocation(
            total_area=current_area,
            max_emissions=50,  # Lower for protected area
            min_carbon_stock=current_area * 300  # Maintain at least 300 tCO2e/ha
        )
        
        # Threat-specific adjustments
        threat_mitigation = self._get_pringombo_threat_mitigation(threat_level)
        
        # Economic value calculation
        avg_stock = self.banjarnegara_data["avg_carbon_stock"]
        total_stock = current_area * avg_stock
        economic_value = total_stock * DEFAULT_CARBON_PRICE
        
        return {
            "zone_optimization": base_optimization,
            "threat_mitigation": threat_mitigation,
            "carbon_metrics": {
                "current_stock": total_stock,
                "per_hectare": avg_stock,
                "economic_value": economic_value
            },
            "expansion_potential": self._assess_expansion_potential(current_area)
        }
    
    def _get_pringombo_threat_mitigation(self, threat_level):
        """Mitigasi ancaman spesifik Pringombo"""
        threats = self.banjarnegara_data["threats"]
        
        mitigation_plans = {
            "low": {
                "patrol_frequency": "2x per minggu",
                "budget_needed": 50000000,  # Rp 50 juta/tahun
                "staff_needed": 4,
                "priority_actions": [
                    "Patroli rutin",
                    "Monitoring vegetasi",
                    "Sosialisasi masyarakat"
                ]
            },
            "medium": {
                "patrol_frequency": "5x per minggu",
                "budget_needed": 150000000,  # Rp 150 juta/tahun
                "staff_needed": 8,
                "priority_actions": [
                    "Patroli intensif",
                    "Early warning system",
                    "Community engagement",
                    "Restorasi 5 ha area kritis"
                ]
            },
            "high": {
                "patrol_frequency": "Harian",
                "budget_needed": 300000000,  # Rp 300 juta/tahun
                "staff_needed": 12,
                "priority_actions": [
                    "Patroli 24/7 dengan GPS",
                    "Drone monitoring",
                    "Law enforcement collaboration",
                    "Urgent restorasi 10+ ha",
                    "Buffer zone management"
                ]
            }
        }
        
        return {
            "threat_level": threat_level,
            "main_threats": threats,
            "mitigation_plan": mitigation_plans.get(threat_level, mitigation_plans["medium"])
        }
    
    def _assess_expansion_potential(self, current_area):
        """Assess potensi perluasan kawasan"""
        max_area = self.banjarnegara_data["area_range"][1]
        expansion_potential = max_area - current_area
        
        if expansion_potential <= 0:
            return {
                "possible": False,
                "message": "Kawasan sudah pada ukuran maksimal"
            }
        
        avg_stock = self.banjarnegara_data["avg_carbon_stock"]
        additional_stock = expansion_potential * avg_stock
        additional_value = additional_stock * DEFAULT_CARBON_PRICE
        
        return {
            "possible": True,
            "expansion_area": expansion_potential,
            "additional_carbon_stock": additional_stock,
            "additional_economic_value": additional_value,
            "recommendation": f"Ekspansi {expansion_potential:.1f} ha dapat menambah "
                             f"{additional_stock:.0f} tCO2e stok karbon"
        }


def generate_actionable_recommendations(carbon_results, optimization_results=None):
    """
    Generate rekomendasi aksi berdasarkan hasil perhitungan
    
    Args:
        carbon_results (dict): Hasil dari calculate_comprehensive_carbon
        optimization_results (dict): Hasil optimasi (optional)
        
    Returns:
        list: List rekomendasi aksi
    """
    recommendations = []
    
    # Cek net carbon
    net_carbon = carbon_results["net_carbon"]["current_net"]
    annual_change = carbon_results["net_carbon"]["annual_change"]
    
    if annual_change < 0:
        recommendations.append({
            "priority": "TINGGI",
            "category": "Emisi",
            "action": f"Net karbon negatif! Emisi ({carbon_results['emissions']['total_emissions']:.1f} tCO2e) "
                     f"melebihi penyerapan ({carbon_results['sequestration']['annual_rate']:.1f} tCO2e). "
                     f"Segera kurangi emisi operasional minimal 30%.",
            "impact": "Critical"
        })
    
    # Cek emisi scope
    emissions = carbon_results["emissions"]
    if emissions["scope1"] > emissions["total_emissions"] * 0.5:
        recommendations.append({
            "priority": "SEDANG",
            "category": "Scope 1",
            "action": f"Scope 1 ({emissions['scope1']:.1f} tCO2e) dominan. "
                     f"Pertimbangkan konversi kendaraan ke listrik/hybrid untuk kurangi 70%.",
            "impact": f"Potensi pengurangan ~{emissions['scope1']*0.7:.1f} tCO2e/tahun"
        })
    
    # Cek SRN eligibility
    if not carbon_results["srn_verification"]["eligible"]:
        issues = carbon_results["srn_verification"]["issues"]
        recommendations.append({
            "priority": "SEDANG",
            "category": "Verifikasi SRN",
            "action": f"Belum eligible untuk SRN. Perbaiki: {', '.join(issues)}",
            "impact": "Required untuk bursa karbon"
        })
    
    # Rekomendasi reforestasi jika stock rendah
    stock = carbon_results["carbon_stock"]["total_stock"]
    carrying_capacity = ECOSYSTEM_TYPES[carbon_results["ecosystem_type"]]["carbon_carrying_capacity"]
    
    if stock < (carrying_capacity * 100 * 0.5):  # kurang dari 50% kapasitas
        recommendations.append({
            "priority": "SEDANG",
            "category": "Stok Karbon",
            "action": f"Stok karbon ({stock:.0f} tCO2e) di bawah 50% kapasitas. "
                     f"Tambah reforestasi 10 ha untuk tingkatkan stok ~20%.",
            "impact": f"Potensi tambahan ~{carrying_capacity*10:.0f} tCO2e"
        })
    
    # Tambah dari optimasi jika ada
    if optimization_results and "recommended_strategies" in optimization_results:
        for strategy in optimization_results["recommended_strategies"][:2]:  # Top 2
            recommendations.append({
                "priority": "SEDANG",
                "category": "Optimasi Emisi",
                "action": strategy["strategy"],
                "impact": f"Pengurangan {strategy['reduction_tco2e']:.1f} tCO2e, "
                         f"investasi Rp {strategy['cost_idr']:,.0f}"
            })
    
    return recommendations
