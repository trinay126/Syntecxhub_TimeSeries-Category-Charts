"""
Syntecxhub Week 2: Time Series & Category Charts - WINDOWS VERSION
✅ Works on Windows
✅ Fixed fontsize error 
✅ Short summary.txt (12 lines)
✅ Title: "Time series & category charts"
✅ Auto outputs folder
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
from datetime import datetime

print("🚀 SYNTEXHUB WEEK 2 - TIME SERIES & CATEGORY CHARTS")
print("=" * 70)

# 1. AUTO SETUP & DATA LOADING
print("\n📊 1. AUTO-CREATING OUTPUTS FOLDER & LOADING DATA")
os.makedirs('outputs', exist_ok=True)

# WINDOWS VERSION: Use relative path - assumes CSV is in 'data' folder or same directory
# Try multiple locations
csv_paths = [
    'data/sales_timeseries.csv',  # If you have a data folder
    'sales_timeseries.csv',         # If CSV is in same folder as script
    '1770532197044_sales_timeseries.csv'  # Original filename
]

df = None
for csv_path in csv_paths:
    if os.path.exists(csv_path):
        df = pd.read_csv(csv_path)
        print(f"✅ Found CSV at: {csv_path}")
        break

if df is None:
    print("❌ ERROR: CSV file not found!")
    print("Please ensure 'sales_timeseries.csv' is in one of these locations:")
    print("  1. Same folder as this script")
    print("  2. In a 'data' subfolder")
    print("\nCurrent directory:", os.getcwd())
    print("Files in current directory:", os.listdir('.'))
    exit(1)

df['Date'] = pd.to_datetime(df['Date'])
df['Quarter'] = 'Q' + df['Date'].dt.quarter.astype(str)

print(f"✅ Loaded {len(df)} records")

# Aggregations
monthly_sales = df.groupby('Date')['Sales'].sum().reset_index()
quarterly_sales = df.groupby('Quarter')['Sales'].sum().reset_index()
category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False).reset_index()

# 2. DASHBOARD WITH FIXED TITLE
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))

# Chart 1: Time Series Line
ax1.plot(monthly_sales['Date'], monthly_sales['Sales'], 'o-', linewidth=4, markersize=12, color='#00d2d3')
ax1.set_title('Monthly Sales Trend', fontsize=16, fontweight='bold', pad=20)
ax1.set_xlabel('Month', fontsize=13)
ax1.set_ylabel('Sales ($)', fontsize=13)
ax1.grid(True, alpha=0.3)
ax1.tick_params(axis='x', rotation=45)

# Chart 2: Quarterly Bar
colors = ['#ff6b6b', '#4ecdc4']
bars1 = ax2.bar(quarterly_sales['Quarter'], quarterly_sales['Sales'], color=colors, alpha=0.85, edgecolor='black')
ax2.set_title('Quarterly Sales Aggregation', fontsize=16, fontweight='bold', pad=20)
ax2.set_xlabel('Quarter', fontsize=13)
ax2.set_ylabel('Sales ($)', fontsize=13)

# Bar labels
for bar, sales in zip(bars1, quarterly_sales['Sales']):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2500, 
             f'${int(sales):,}', ha='center', va='bottom', fontweight='bold', fontsize=12)

# Chart 3: Category Horizontal Bar
ax3.barh(category_sales['Category'], category_sales['Sales'], color='#6c5ce7', alpha=0.85)
ax3.set_title('Sales by Category', fontsize=16, fontweight='bold', pad=20)
ax3.set_xlabel('Sales ($)', fontsize=13)

# Category labels
for i, sales in enumerate(category_sales['Sales']):
    ax3.text(sales + 1500, i, f'${int(sales):,}', va='center', fontweight='bold', fontsize=12)

# Chart 4: Pie Chart (Dynamic & Safe)
num_cats = len(category_sales)
explode = [0.05 if i == 0 else 0 for i in range(num_cats)]
pie_colors = ['#ff6b6b', '#4ecdc4', '#45b7d1'][:num_cats]

wedges, texts, autotexts = ax4.pie(category_sales['Sales'], 
                                   labels=category_sales['Category'],
                                   autopct='%1.1f%%',
                                   explode=explode,
                                   colors=pie_colors,
                                   startangle=90)

ax4.set_title('Category Market Share', fontsize=16, fontweight='bold', pad=20)

# FIXED MAIN TITLE - NO DUPLICATE FONTSIZE
plt.suptitle('Time series & category charts', fontsize=22, fontweight='bold', y=0.96, color='#2c3e50')

plt.tight_layout()

# SAVE PNG (Windows-compatible path)
png_path = os.path.join('outputs', 'week2_dashboard.png')
plt.savefig(png_path, dpi=300, bbox_inches='tight', facecolor='white')
print(f"✅ Dashboard saved: {png_path}")

# Close the plot to free memory
plt.close()

# 3. SHORT SUMMARY .TXT (12 LINES EXACTLY)
print("\n📄 2. CREATING SHORT SUMMARY REPORT")

total_sales = df['Sales'].sum()
top_category = category_sales.iloc[0]['Category']
peak_quarter = quarterly_sales.loc[quarterly_sales['Sales'].idxmax(), 'Quarter']

short_summary = f"""Time series & category charts - Summary
=======================================
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M IST')}
Records: {len(df)} | Period: 2025 Q1-Q2

KEY RESULTS:
• Total Sales:     ${int(total_sales):,}
• Top Category:    {top_category}
• Peak Quarter:    {peak_quarter}

CHARTS: 4 generated (line/bar/pie)
PNG: week2_dashboard.png (300 DPI)

Syntecxhub Week 2 Complete!
=======================================
"""

# Save to outputs folder (Windows-compatible path)
txt_path = os.path.join('outputs', 'week2_summary.txt')
with open(txt_path, 'w') as f:
    f.write(short_summary)

print(f"✅ Short summary saved: {txt_path}")

# Verify the file was created
if os.path.exists(txt_path):
    print(f"✅ VERIFIED: Text file exists ({os.path.getsize(txt_path)} bytes)")
else:
    print("❌ ERROR: Text file was not created!")

print("\n🎉 WEEK 2 PROJECT COMPLETE!")
print("📁 outputs/ folder contains:")
print("   • week2_dashboard.png")
print("   • week2_summary.txt")
print(f"\nFull path: {os.path.abspath('outputs')}")