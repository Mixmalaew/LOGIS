#!/usr/bin/env python
# -*- coding: utf-8 -*-

import openpyxl
from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from datetime import datetime
import csv
import math

# Read CSV data
data = []
with open('tracking_data.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        data.append(row)

# Create workbook
wb = openpyxl.Workbook()

# ============ Sheet 1: ข้อมูลพัสดุ ============
ws1 = wb.active
ws1.title = 'ข้อมูลพัสดุ'

headers = ['Tracking Number', 'ผู้ส่ง', 'ผู้รับ', 'สถานะปัจจุบัน', 'Latitude', 'Longitude', 
           'Timestamp', 'ความเร็ว (km/h)', 'ระยะทางเหลือ (km)', 'Lat ปลายทาง', 'Lon ปลายทาง',
           'ระยะทางจริง (km)']

# Styling
header_fill = PatternFill(start_color='2563eb', end_color='2563eb', fill_type='solid')
header_font = Font(bold=True, color='FFFFFF', size=11)
border = Border(
    left=Side(style='thin'),
    right=Side(style='thin'),
    top=Side(style='thin'),
    bottom=Side(style='thin')
)

# Add headers
for col, header in enumerate(headers, 1):
    cell = ws1.cell(row=1, column=col)
    cell.value = header
    cell.fill = header_fill
    cell.font = header_font
    cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    cell.border = border

ws1.row_dimensions[1].height = 25

# Function to calculate Haversine distance
def haversine(lat1, lon1, lat2, lon2):
    R = 6371  # Earth's radius in km
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

# Add data
for row_idx, item in enumerate(data, 2):
    lat1 = float(item.get('Latitude', 0))
    lon1 = float(item.get('Longitude', 0))
    lat2 = float(item.get('Lat_dest', 0))
    lon2 = float(item.get('Lon_dest', 0))
    
    distance = haversine(lat1, lon1, lat2, lon2)
    
    ws1.cell(row=row_idx, column=1).value = item.get('Tracking_Number', '')
    ws1.cell(row=row_idx, column=2).value = item.get('ผู้ส่ง', '')
    ws1.cell(row=row_idx, column=3).value = item.get('ผู้รับ', '')
    ws1.cell(row=row_idx, column=4).value = item.get('สถานะปัจจุบัน', '')
    ws1.cell(row=row_idx, column=5).value = lat1
    ws1.cell(row=row_idx, column=6).value = lon1
    ws1.cell(row=row_idx, column=7).value = item.get('Timestamp', '')
    ws1.cell(row=row_idx, column=8).value = float(item.get('ความเร็ว_kmh', 0))
    ws1.cell(row=row_idx, column=9).value = float(item.get('ระยะทางเหลือ_km', 0))
    ws1.cell(row=row_idx, column=10).value = lat2
    ws1.cell(row=row_idx, column=11).value = lon2
    ws1.cell(row=row_idx, column=12).value = round(distance, 2)
    
    # Apply borders and formatting
    for col in range(1, 13):
        cell = ws1.cell(row=row_idx, column=col)
        cell.border = border
        if col in [5, 6, 8, 9, 10, 11, 12]:
            cell.alignment = Alignment(horizontal='right')
            if col in [5, 6, 10, 11]:
                cell.number_format = '0.0000'
            else:
                cell.number_format = '0.00'
    
    # Color code by status
    status = item.get('สถานะปัจจุบัน', '')
    if status == 'กำลังขนส่ง':
        ws1.cell(row=row_idx, column=4).fill = PatternFill(start_color='fed7aa', end_color='fed7aa', fill_type='solid')
    elif status == 'ถึงแล้ว':
        ws1.cell(row=row_idx, column=4).fill = PatternFill(start_color='d1fae5', end_color='d1fae5', fill_type='solid')
    elif status == 'รออนุมัติผู้รับ':
        ws1.cell(row=row_idx, column=4).fill = PatternFill(start_color='fecaca', end_color='fecaca', fill_type='solid')

# Set column widths
widths = [15, 18, 18, 15, 12, 12, 20, 12, 12, 12, 12, 15]
for col, width in enumerate(widths, 1):
    ws1.column_dimensions[get_column_letter(col)].width = width

# ============ Sheet 2: Dashboard ============
ws2 = wb.create_sheet('Dashboard')

# Title
ws2['A1'].value = 'ระบบติดตามพัสดุแบบเรียลไทม์ - Dashboard'
ws2['A1'].font = Font(bold=True, size=16, color='FFFFFF')
ws2['A1'].fill = PatternFill(start_color='667eea', end_color='667eea', fill_type='solid')
ws2['A1'].alignment = Alignment(horizontal='center', vertical='center')
ws2.merge_cells('A1:D1')
ws2.row_dimensions[1].height = 30

# Stats section
ws2['A3'].value = 'สรุปสถานการณ์พัสดุ'
ws2['A3'].font = Font(bold=True, size=12)

stats_row = 4
ws2[f'A{stats_row}'].value = 'สถานะ'
ws2[f'B{stats_row}'].value = 'จำนวน'
ws2[f'A{stats_row}'].font = Font(bold=True)
ws2[f'B{stats_row}'].font = Font(bold=True)
ws2[f'A{stats_row}'].fill = PatternFill(start_color='e0e7ff', end_color='e0e7ff', fill_type='solid')
ws2[f'B{stats_row}'].fill = PatternFill(start_color='e0e7ff', end_color='e0e7ff', fill_type='solid')

# Count by status
statuses = {}
for item in data:
    status = item.get('สถานะปัจจุบัน', 'ไม่ระบุ')
    statuses[status] = statuses.get(status, 0) + 1

row = stats_row + 1
ws2[f'A{row}'].value = 'พัสดุทั้งหมด'
ws2[f'B{row}'].value = len(data)
ws2[f'B{row}'].font = Font(bold=True, size=12)
row += 1

for status, count in statuses.items():
    ws2[f'A{row}'].value = status
    ws2[f'B{row}'].value = count
    row += 1

ws2.column_dimensions['A'].width = 25
ws2.column_dimensions['B'].width = 15

# ============ Sheet 3: สูตรคำนวณ ============
ws3 = wb.create_sheet('สูตร & หมายเหตุ')

ws3['A1'].value = 'คำอธิบายสูตรและการคำนวณ'
ws3['A1'].font = Font(bold=True, size=14)
ws3.merge_cells('A1:B1')

ws3['A3'].value = '1. สูตร Haversine - คำนวณระยะทาง'
ws3['A3'].font = Font(bold=True, size=11)

ws3['A4'].value = 'สูตรในรูปแบบ Excel:'
ws3['A5'].value = '=6371 * 2 * ASIN(SQRT(SIN(RADIANS(Lat2-Lat1)/2)^2 + COS(RADIANS(Lat1)) * COS(RADIANS(Lat2)) * SIN(RADIANS(Lon2-Lon1)/2)^2))'
ws3['A5'].font = Font(italic=True, color='0070c0')

ws3['A7'].value = 'อธิบาย:'
ws3['A8'].value = '- R = 6371 (รัศมีโลกเป็นกิโลเมตร)'
ws3['A9'].value = '- Lat1, Lon1 = ตำแหน่งปัจจุบัน (Latitude, Longitude)'
ws3['A10'].value = '- Lat2, Lon2 = ตำแหน่งปลายทาง'
ws3['A11'].value = '- ผลลัพธ์ = ระยะทางจริงในหน่วยกิโลเมตร'

ws3['A13'].value = '2. เวลาเดินทางโดยประมาณ'
ws3['A13'].font = Font(bold=True, size=11)

ws3['A14'].value = 'สูตร: = ระยะทาง / ความเร็วเฉลี่ย (ชั่วโมง)'

ws3.column_dimensions['A'].width = 100
ws3.column_dimensions['B'].width = 20

# Save
wb.save('tracking_system.xlsx')
print('✅ สร้าง tracking_system.xlsx สำเร็จ!')
print(f'📦 จำนวนพัสดุทั้งหมด: {len(data)}')
print(f'✅ ไฟล์พร้อมใช้งานแล้ว')
