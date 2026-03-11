"""
Visualization Module
Modul untuk visualisasi data karbon dan emisi
Author: Ary HH (Caterya Tech)
Email: [cateryatech@proton.me]
"""

import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend untuk Streamlit
import numpy as np
from config import COLOR_SCHEME
import io


def create_carbon_stock_breakdown_chart(carbon_stock_data, dark_mode=False):
    """
    Buat pie chart breakdown stok karbon (AGB, BGB, SOC)
    
    Args:
        carbon_stock_data (dict): Data dari calculate_total_carbon_stock
        dark_mode (bool): Gunakan tema gelap
        
    Returns:
        matplotlib.figure.Figure: Chart object
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Set background color
    bg_color = COLOR_SCHEME["background_dark"] if dark_mode else COLOR_SCHEME["background"]
    text_color = "white" if dark_mode else "black"
    
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    
    # Data
    labels = ['Above Ground\nBiomass (AGB)', 'Below Ground\nBiomass (BGB)', 
              'Soil Organic\nCarbon (SOC)']
    sizes = [
        carbon_stock_data.get("agb_carbon", 0),
        carbon_stock_data.get("bgb_carbon", 0),
        carbon_stock_data.get("soc_carbon", 0)
    ]
    
    # Colors
    colors = ['#2E7D32', '#66BB6A', '#8D6E63']
    
    # Plot
    wedges, texts, autotexts = ax.pie(
        sizes, labels=labels, autopct='%1.1f%%',
        colors=colors, startangle=90,
        textprops={'color': text_color, 'fontsize': 11}
    )
    
    # Make percentage text bold
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
        autotext.set_fontsize(12)
    
    ax.set_title('Distribusi Stok Karbon', fontsize=14, fontweight='bold', 
                 color=text_color, pad=20)
    
    plt.tight_layout()
    return fig


def create_emissions_breakdown_chart(emissions_data, dark_mode=False):
    """
    Buat bar chart breakdown emisi per Scope
    
    Args:
        emissions_data (dict): Data dari calculate_operational_emissions
        dark_mode (bool): Gunakan tema gelap
        
    Returns:
        matplotlib.figure.Figure: Chart object
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Set background
    bg_color = COLOR_SCHEME["background_dark"] if dark_mode else COLOR_SCHEME["background"]
    text_color = "white" if dark_mode else "black"
    
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    
    # Data
    scopes = ['Scope 1\n(Bahan Bakar)', 'Scope 2\n(Listrik)', 'Scope 3\n(Lainnya)']
    emissions = [
        emissions_data.get("scope1", 0),
        emissions_data.get("scope2", 0),
        emissions_data.get("scope3", 0)
    ]
    
    # Colors
    colors = [COLOR_SCHEME["scope1"], COLOR_SCHEME["scope2"], COLOR_SCHEME["scope3"]]
    
    # Plot
    bars = ax.bar(scopes, emissions, color=colors, alpha=0.8, edgecolor=text_color, linewidth=1.5)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}\ntCO2e',
                ha='center', va='bottom', fontweight='bold',
                color=text_color, fontsize=10)
    
    ax.set_ylabel('Emisi (tCO2e/tahun)', fontsize=12, fontweight='bold', color=text_color)
    ax.set_title('Breakdown Emisi Operasional', fontsize=14, fontweight='bold', 
                 color=text_color, pad=20)
    ax.tick_params(colors=text_color)
    ax.spines['bottom'].set_color(text_color)
    ax.spines['left'].set_color(text_color)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Grid
    ax.grid(axis='y', alpha=0.3, color=text_color, linestyle='--')
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    return fig


def create_net_carbon_comparison_chart(carbon_stock, sequestration, emissions, dark_mode=False):
    """
    Buat bar chart perbandingan stok vs penyerapan vs emisi
    
    Args:
        carbon_stock (float): Total stok karbon (tCO2e)
        sequestration (float): Penyerapan tahunan (tCO2e/tahun)
        emissions (float): Emisi tahunan (tCO2e/tahun)
        dark_mode (bool): Gunakan tema gelap
        
    Returns:
        matplotlib.figure.Figure: Chart object
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Set background
    bg_color = COLOR_SCHEME["background_dark"] if dark_mode else COLOR_SCHEME["background"]
    text_color = "white" if dark_mode else "black"
    
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    
    # Data
    categories = ['Stok Karbon\nTotal', 'Penyerapan\nTahunan (+)', 'Emisi\nTahunan (-)']
    values = [carbon_stock, sequestration, emissions]
    colors = [COLOR_SCHEME["carbon_stock"], COLOR_SCHEME["sequestration"], 
              COLOR_SCHEME["scope1"]]
    
    # Plot
    bars = ax.bar(categories, values, color=colors, alpha=0.8, edgecolor=text_color, linewidth=1.5)
    
    # Add value labels
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.0f}\ntCO2e',
                ha='center', va='bottom', fontweight='bold',
                color=text_color, fontsize=11)
    
    ax.set_ylabel('Karbon (tCO2e)', fontsize=12, fontweight='bold', color=text_color)
    ax.set_title('Perbandingan Stok, Penyerapan, dan Emisi Karbon', 
                 fontsize=14, fontweight='bold', color=text_color, pad=20)
    ax.tick_params(colors=text_color)
    ax.spines['bottom'].set_color(text_color)
    ax.spines['left'].set_color(text_color)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Grid
    ax.grid(axis='y', alpha=0.3, color=text_color, linestyle='--')
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    return fig


def create_projection_chart(projections, dark_mode=False):
    """
    Buat line chart proyeksi net karbon multi-tahun
    
    Args:
        projections (dict): Proyeksi dari calculate_net_carbon
        dark_mode (bool): Gunakan tema gelap
        
    Returns:
        matplotlib.figure.Figure: Chart object
    """
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Set background
    bg_color = COLOR_SCHEME["background_dark"] if dark_mode else COLOR_SCHEME["background"]
    text_color = "white" if dark_mode else "black"
    
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    
    # Data
    years = [0] + list(projections.keys())
    values = [projections.get(0, 0)] + [projections[y] for y in sorted(projections.keys()) if y != 0]
    
    # Plot
    ax.plot(years, values, marker='o', linewidth=3, markersize=10,
            color=COLOR_SCHEME["net_carbon"], label='Proyeksi Net Karbon')
    
    # Fill area
    ax.fill_between(years, values, alpha=0.3, color=COLOR_SCHEME["net_carbon"])
    
    # Add value labels
    for year, value in zip(years, values):
        ax.text(year, value, f'{value:.0f}', ha='center', va='bottom',
                fontweight='bold', color=text_color, fontsize=10)
    
    ax.set_xlabel('Tahun', fontsize=12, fontweight='bold', color=text_color)
    ax.set_ylabel('Net Karbon (tCO2e)', fontsize=12, fontweight='bold', color=text_color)
    ax.set_title('Proyeksi Net Karbon Multi-Tahun', fontsize=14, fontweight='bold',
                 color=text_color, pad=20)
    ax.tick_params(colors=text_color)
    ax.spines['bottom'].set_color(text_color)
    ax.spines['left'].set_color(text_color)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Grid
    ax.grid(True, alpha=0.3, color=text_color, linestyle='--')
    ax.set_axisbelow(True)
    
    # Legend
    ax.legend(loc='best', facecolor=bg_color, edgecolor=text_color, 
              labelcolor=text_color)
    
    plt.tight_layout()
    return fig


def create_comparison_infographic(comparisons, carbon_amount, dark_mode=False):
    """
    Buat infografis perbandingan karbon (pohon, mobil, rumah tangga)
    
    Args:
        comparisons (dict): Data perbandingan
        carbon_amount (float): Jumlah karbon (tCO2e)
        dark_mode (bool): Gunakan tema gelap
        
    Returns:
        matplotlib.figure.Figure: Chart object
    """
    fig, ax = plt.subplots(figsize=(12, 4))
    
    # Set background
    bg_color = COLOR_SCHEME["background_dark"] if dark_mode else COLOR_SCHEME["background"]
    text_color = "white" if dark_mode else "black"
    
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    ax.axis('off')
    
    # Title
    fig.text(0.5, 0.95, f'{carbon_amount:.0f} tCO2e setara dengan:', 
             ha='center', fontsize=16, fontweight='bold', color=text_color)
    
    # Icons and text (using text for simplicity)
    comparisons_data = [
        ('🌳', f"{comparisons['trees_planted']:.0f} pohon ditanam\n& tumbuh 1 tahun"),
        ('🚗', f"{comparisons['cars_annual']:.0f} mobil berjalan\n1 tahun"),
        ('🏠', f"{comparisons['households_annual']:.0f} rumah tangga\n1 tahun")
    ]
    
    x_positions = [0.2, 0.5, 0.8]
    
    for i, (icon, text) in enumerate(comparisons_data):
        # Icon
        fig.text(x_positions[i], 0.6, icon, ha='center', fontsize=60)
        # Text
        fig.text(x_positions[i], 0.3, text, ha='center', fontsize=12,
                color=text_color, va='top')
    
    plt.tight_layout()
    return fig


def create_zone_allocation_chart(zone_allocation, dark_mode=False):
    """
    Buat chart alokasi zona optimal
    
    Args:
        zone_allocation (dict): Hasil dari optimize_zone_allocation
        dark_mode (bool): Gunakan tema gelap
        
    Returns:
        matplotlib.figure.Figure: Chart object
    """
    if zone_allocation.get("status") != "Optimal":
        # Return empty figure jika tidak optimal
        fig, ax = plt.subplots(figsize=(8, 6))
        ax.text(0.5, 0.5, 'Optimasi Tidak Feasible', ha='center', va='center',
                fontsize=14, fontweight='bold')
        ax.axis('off')
        return fig
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Set background
    bg_color = COLOR_SCHEME["background_dark"] if dark_mode else COLOR_SCHEME["background"]
    text_color = "white" if dark_mode else "black"
    
    fig.patch.set_facecolor(bg_color)
    for ax in [ax1, ax2]:
        ax.set_facecolor(bg_color)
    
    # Chart 1: Proporsi zona
    labels = ['Zona Inti', 'Zona Pemanfaatan', 'Zona Rehabilitasi']
    sizes = [
        zone_allocation['zone_core'],
        zone_allocation['zone_utilization'],
        zone_allocation['zone_rehabilitation']
    ]
    colors = ['#1B5E20', '#F57F17', '#BF360C']
    
    wedges, texts, autotexts = ax1.pie(
        sizes, labels=labels, autopct='%1.1f%%',
        colors=colors, startangle=90,
        textprops={'color': text_color, 'fontsize': 10}
    )
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax1.set_title('Alokasi Zona Optimal (%)', fontsize=12, fontweight='bold',
                  color=text_color)
    
    # Chart 2: Area breakdown
    area_breakdown = zone_allocation.get('area_breakdown', {})
    zones_area = ['Inti', 'Pemanfaatan', 'Rehabilitasi']
    areas = [
        area_breakdown.get('core_area', 0),
        area_breakdown.get('utilization_area', 0),
        area_breakdown.get('rehabilitation_area', 0)
    ]
    
    bars = ax2.bar(zones_area, areas, color=colors, alpha=0.8, 
                   edgecolor=text_color, linewidth=1.5)
    
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f} ha',
                ha='center', va='bottom', fontweight='bold',
                color=text_color, fontsize=10)
    
    ax2.set_ylabel('Luas (ha)', fontsize=11, fontweight='bold', color=text_color)
    ax2.set_title('Luas per Zona (ha)', fontsize=12, fontweight='bold',
                  color=text_color)
    ax2.tick_params(colors=text_color)
    ax2.spines['bottom'].set_color(text_color)
    ax2.spines['left'].set_color(text_color)
    ax2.spines['top'].set_visible(False)
    ax2.spines['right'].set_visible(False)
    ax2.grid(axis='y', alpha=0.3, color=text_color, linestyle='--')
    ax2.set_axisbelow(True)
    
    plt.tight_layout()
    return fig


def create_uncertainty_chart(value, uncertainty, label="Karbon", dark_mode=False):
    """
    Buat chart dengan error bars untuk menunjukkan uncertainty
    
    Args:
        value (float): Nilai utama
        uncertainty (float): Nilai uncertainty (±)
        label (str): Label untuk nilai
        dark_mode (bool): Gunakan tema gelap
        
    Returns:
        matplotlib.figure.Figure: Chart object
    """
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # Set background
    bg_color = COLOR_SCHEME["background_dark"] if dark_mode else COLOR_SCHEME["background"]
    text_color = "white" if dark_mode else "black"
    
    fig.patch.set_facecolor(bg_color)
    ax.set_facecolor(bg_color)
    
    # Plot with error bar
    ax.errorbar([1], [value], yerr=[uncertainty], 
                fmt='o', markersize=15, capsize=10, capthick=2,
                color=COLOR_SCHEME["net_carbon"], ecolor=text_color,
                linewidth=3)
    
    # Add confidence interval lines
    ax.axhline(y=value + uncertainty, color=text_color, linestyle='--', 
               alpha=0.5, linewidth=1.5)
    ax.axhline(y=value - uncertainty, color=text_color, linestyle='--', 
               alpha=0.5, linewidth=1.5)
    
    # Labels
    ax.text(1, value, f'{value:.1f} tCO2e\n±{uncertainty:.1f}',
            ha='left', va='center', fontsize=12, fontweight='bold',
            color=text_color, bbox=dict(boxstyle='round', facecolor=bg_color, 
                                        edgecolor=text_color, alpha=0.8))
    
    ax.set_xlim(0.5, 1.5)
    ax.set_ylabel(f'{label} (tCO2e)', fontsize=12, fontweight='bold', color=text_color)
    ax.set_title(f'{label} dengan Confidence Interval (±{(uncertainty/value*100):.0f}%)',
                 fontsize=14, fontweight='bold', color=text_color, pad=20)
    ax.set_xticks([])
    ax.tick_params(colors=text_color)
    ax.spines['bottom'].set_color(text_color)
    ax.spines['left'].set_color(text_color)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.grid(axis='y', alpha=0.3, color=text_color, linestyle='--')
    
    plt.tight_layout()
    return fig


def fig_to_buffer(fig):
    """
    Convert matplotlib figure to buffer untuk Streamlit
    
    Args:
        fig: matplotlib figure
        
    Returns:
        io.BytesIO: Buffer object
    """
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    return buf
