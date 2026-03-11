"""
Export Handler Module
Modul untuk export hasil ke berbagai format (CSV, Excel, PDF)
Author: Ary HH
Email: [cateryatech@proton.me]
"""

import pandas as pd
from fpdf import FPDF
import io
from datetime import datetime
from config import *


def export_to_csv(calculation_results, input_params):
    """
    Export hasil perhitungan ke CSV
    
    Args:
        calculation_results (dict): Hasil perhitungan
        input_params (dict): Parameter input
        
    Returns:
        str: CSV string
    """
    # Prepare data
    data = {
        'Parameter': [],
        'Nilai': [],
        'Satuan': []
    }
    
    # Input parameters
    data['Parameter'].extend([
        'Tanggal Perhitungan',
        'Tipe Ekosistem',
        'Luas Kawasan',
        'Diameter Batang',
        'Tinggi Pohon',
        'Deforestasi',
        'Reforestasi',
        'Konsumsi Bahan Bakar',
        'Konsumsi Listrik',
        'Volume Sampah'
    ])
    
    data['Nilai'].extend([
        datetime.now().strftime('%Y-%m-%d %H:%M'),
        input_params.get('ecosystem_type', 'N/A'),
        input_params.get('area', 0),
        input_params.get('dbh', 0),
        input_params.get('height', 0),
        input_params.get('deforestation', 0),
        input_params.get('reforestation', 0),
        input_params.get('fuel', 0),
        input_params.get('electricity', 0),
        input_params.get('waste', 0)
    ])
    
    data['Satuan'].extend([
        '',
        '',
        'ha',
        'cm',
        'm',
        'ha/tahun',
        'ha/tahun',
        'L/tahun',
        'kWh/tahun',
        'ton/tahun'
    ])
    
    # Results
    data['Parameter'].extend([
        '',
        '=== HASIL PERHITUNGAN ===',
        'Stok Karbon Total',
        'AGB Carbon',
        'BGB Carbon',
        'SOC Carbon',
        'Penyerapan Tahunan',
        'Emisi Scope 1',
        'Emisi Scope 2',
        'Emisi Scope 3',
        'Total Emisi',
        'Net Karbon',
        'Perubahan Tahunan',
        'Nilai Ekonomi',
        'SRN Eligible'
    ])
    
    data['Nilai'].extend([
        '',
        '',
        calculation_results['carbon_stock']['total_stock'],
        calculation_results['carbon_stock']['agb_carbon'],
        calculation_results['carbon_stock']['bgb_carbon'],
        calculation_results['carbon_stock']['soc_carbon'],
        calculation_results['sequestration']['annual_rate'],
        calculation_results['emissions']['scope1'],
        calculation_results['emissions']['scope2'],
        calculation_results['emissions']['scope3'],
        calculation_results['emissions']['total_emissions'],
        calculation_results['net_carbon']['current_net'],
        calculation_results['net_carbon']['annual_change'],
        calculation_results['economic_value']['total_value_idr'],
        'Ya' if calculation_results['srn_verification']['eligible'] else 'Tidak'
    ])
    
    data['Satuan'].extend([
        '',
        '',
        'tCO2e',
        'tCO2e',
        'tCO2e',
        'tCO2e',
        'tCO2e/tahun',
        'tCO2e/tahun',
        'tCO2e/tahun',
        'tCO2e/tahun',
        'tCO2e/tahun',
        'tCO2e',
        'tCO2e/tahun',
        'Rupiah',
        ''
    ])
    
    df = pd.DataFrame(data)
    return df.to_csv(index=False)


def export_to_excel(calculation_results, input_params):
    """
    Export hasil perhitungan ke Excel dengan multiple sheets
    
    Returns:
        io.BytesIO: Excel file buffer
    """
    output = io.BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        # Sheet 1: Summary
        summary_data = {
            'Metrik': [
                'Stok Karbon Total',
                'Penyerapan Tahunan',
                'Total Emisi',
                'Net Karbon',
                'Nilai Ekonomi'
            ],
            'Nilai': [
                calculation_results['carbon_stock']['total_stock'],
                calculation_results['sequestration']['annual_rate'],
                calculation_results['emissions']['total_emissions'],
                calculation_results['net_carbon']['current_net'],
                calculation_results['economic_value']['total_value_idr']
            ],
            'Satuan': [
                'tCO2e',
                'tCO2e/tahun',
                'tCO2e/tahun',
                'tCO2e',
                'Rupiah'
            ]
        }
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Ringkasan', index=False)
        
        # Sheet 2: Carbon Stock Breakdown
        stock_data = {
            'Komponen': ['AGB', 'BGB', 'SOC', 'Total'],
            'Nilai (tCO2e)': [
                calculation_results['carbon_stock']['agb_carbon'],
                calculation_results['carbon_stock']['bgb_carbon'],
                calculation_results['carbon_stock']['soc_carbon'],
                calculation_results['carbon_stock']['total_stock']
            ]
        }
        df_stock = pd.DataFrame(stock_data)
        df_stock.to_excel(writer, sheet_name='Stok Karbon', index=False)
        
        # Sheet 3: Emissions Breakdown
        emissions_data = {
            'Scope': ['Scope 1', 'Scope 2', 'Scope 3', 'Total'],
            'Nilai (tCO2e/tahun)': [
                calculation_results['emissions']['scope1'],
                calculation_results['emissions']['scope2'],
                calculation_results['emissions']['scope3'],
                calculation_results['emissions']['total_emissions']
            ]
        }
        df_emissions = pd.DataFrame(emissions_data)
        df_emissions.to_excel(writer, sheet_name='Emisi', index=False)
        
        # Sheet 4: Projections
        projections = calculation_results['net_carbon']['projections']
        proj_data = {
            'Tahun': [0] + list(projections.keys()),
            'Net Karbon (tCO2e)': [calculation_results['carbon_stock']['total_stock']] + 
                                  [projections[y] for y in sorted(projections.keys())]
        }
        df_proj = pd.DataFrame(proj_data)
        df_proj.to_excel(writer, sheet_name='Proyeksi', index=False)
        
        # Sheet 5: Input Parameters
        param_data = {
            'Parameter': list(input_params.keys()),
            'Nilai': list(input_params.values())
        }
        df_params = pd.DataFrame(param_data)
        df_params.to_excel(writer, sheet_name='Parameter Input', index=False)
    
    output.seek(0)
    return output


def export_to_pdf(calculation_results, input_params):
    """
    Export hasil perhitungan ke PDF
    
    Returns:
        bytes: PDF file bytes
    """
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font('Arial', 'B', 16)
    pdf.cell(0, 10, 'Laporan Perhitungan Karbon', 0, 1, 'C')
    pdf.cell(0, 10, 'Conservation Area Carbon Management Optimizer', 0, 1, 'C')
    
    # Date
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 10, f"Tanggal: {datetime.now().strftime('%d %B %Y')}", 0, 1, 'C')
    pdf.ln(5)
    
    # Author
    pdf.set_font('Arial', 'I', 9)
    pdf.cell(0, 5, f'Created by {APP_AUTHOR} ({APP_EMAIL})', 0, 1, 'C')
    pdf.ln(10)
    
    # Section: Input Parameters
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '1. Parameter Input', 0, 1)
    pdf.ln(2)
    
    pdf.set_font('Arial', '', 10)
    pdf.cell(90, 8, 'Tipe Ekosistem:', 0, 0)
    pdf.cell(0, 8, str(input_params.get('ecosystem_type', 'N/A')), 0, 1)
    
    pdf.cell(90, 8, 'Luas Kawasan:', 0, 0)
    pdf.cell(0, 8, f"{input_params.get('area', 0):.2f} ha", 0, 1)
    
    pdf.cell(90, 8, 'Konsumsi Bahan Bakar:', 0, 0)
    pdf.cell(0, 8, f"{input_params.get('fuel', 0):.2f} L/tahun", 0, 1)
    
    pdf.cell(90, 8, 'Konsumsi Listrik:', 0, 0)
    pdf.cell(0, 8, f"{input_params.get('electricity', 0):.2f} kWh/tahun", 0, 1)
    
    pdf.ln(5)
    
    # Section: Results
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '2. Hasil Perhitungan', 0, 1)
    pdf.ln(2)
    
    # Stok Karbon
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Stok Karbon', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    pdf.cell(90, 7, '  Total Stok Karbon:', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['carbon_stock']['total_stock']:.2f} tCO2e", 0, 1)
    
    pdf.cell(90, 7, '  AGB Carbon:', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['carbon_stock']['agb_carbon']:.2f} tCO2e", 0, 1)
    
    pdf.cell(90, 7, '  BGB Carbon:', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['carbon_stock']['bgb_carbon']:.2f} tCO2e", 0, 1)
    
    pdf.cell(90, 7, '  SOC Carbon:', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['carbon_stock']['soc_carbon']:.2f} tCO2e", 0, 1)
    
    pdf.ln(3)
    
    # Penyerapan
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Penyerapan Karbon', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    pdf.cell(90, 7, '  Penyerapan Tahunan:', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['sequestration']['annual_rate']:.2f} tCO2e/tahun", 0, 1)
    
    pdf.ln(3)
    
    # Emisi
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Emisi Operasional', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    pdf.cell(90, 7, '  Scope 1 (Bahan Bakar):', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['emissions']['scope1']:.2f} tCO2e/tahun", 0, 1)
    
    pdf.cell(90, 7, '  Scope 2 (Listrik):', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['emissions']['scope2']:.2f} tCO2e/tahun", 0, 1)
    
    pdf.cell(90, 7, '  Scope 3 (Lainnya):', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['emissions']['scope3']:.2f} tCO2e/tahun", 0, 1)
    
    pdf.cell(90, 7, '  Total Emisi:', 0, 0)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 7, f"{calculation_results['emissions']['total_emissions']:.2f} tCO2e/tahun", 0, 1)
    
    pdf.ln(3)
    
    # Net Carbon
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Net Karbon', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    pdf.cell(90, 7, '  Net Karbon:', 0, 0)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 7, f"{calculation_results['net_carbon']['current_net']:.2f} tCO2e", 0, 1)
    
    pdf.set_font('Arial', '', 10)
    pdf.cell(90, 7, '  Perubahan Tahunan:', 0, 0)
    pdf.cell(0, 7, f"{calculation_results['net_carbon']['annual_change']:.2f} tCO2e/tahun", 0, 1)
    
    pdf.ln(3)
    
    # Nilai Ekonomi
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Nilai Ekonomi', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    pdf.cell(90, 7, '  Total Nilai Ekonomi:', 0, 0)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 7, f"Rp {calculation_results['economic_value']['total_value_idr']:,.0f}", 0, 1)
    
    pdf.ln(3)
    
    # SRN Verification
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, 'Verifikasi SRN', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    eligible = 'Ya' if calculation_results['srn_verification']['eligible'] else 'Tidak'
    pdf.cell(90, 7, '  Eligible untuk SRN:', 0, 0)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 7, eligible, 0, 1)
    
    if not calculation_results['srn_verification']['eligible']:
        pdf.set_font('Arial', 'I', 9)
        pdf.cell(0, 6, '  Issues:', 0, 1)
        for issue in calculation_results['srn_verification']['issues']:
            pdf.cell(0, 5, f"    - {issue}", 0, 1)
    
    # New page for projections
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, '3. Proyeksi Multi-Tahun', 0, 1)
    pdf.ln(2)
    
    pdf.set_font('Arial', '', 10)
    projections = calculation_results['net_carbon']['projections']
    
    for year in sorted(projections.keys()):
        pdf.cell(90, 7, f'  Tahun {year}:', 0, 0)
        pdf.cell(0, 7, f"{projections[year]:.2f} tCO2e", 0, 1)
    
    pdf.ln(5)
    
    # Disclaimer
    pdf.set_font('Arial', 'I', 8)
    pdf.multi_cell(0, 5, DISCLAIMER.replace('⚠️', '').replace('**', ''))
    
    # Footer
    pdf.ln(10)
    pdf.set_font('Arial', 'I', 8)
    pdf.cell(0, 5, f'Generated by Conservation Area Carbon Management Optimizer v{APP_VERSION}', 0, 1, 'C')
    pdf.cell(0, 5, f'{APP_AUTHOR} - {APP_EMAIL}', 0, 1, 'C')
    
    return bytes(pdf.output())
