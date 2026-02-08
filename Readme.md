# 📊 Syntecxhub Week 2: Time Series & Category Charts

A comprehensive Python data visualization project that generates professional sales analytics dashboards with time series analysis and category breakdowns.

## 🎯 Project Overview

This project creates a multi-chart dashboard analyzing sales data across different dimensions:
- **Time Series Analysis**: Monthly sales trends
- **Quarterly Aggregation**: Performance by quarter
- **Category Analysis**: Sales distribution by product category
- **Market Share**: Visual breakdown of category proportions

## ✨ Features

- ✅ **4 Professional Charts**: Line, bar, horizontal bar, and pie charts
- ✅ **Auto-generated Summary Report**: Text file with key metrics
- ✅ **High-Quality Output**: 300 DPI PNG dashboard
- ✅ **Smart File Detection**: Automatically finds CSV in multiple locations
- ✅ **Cross-Platform**: Works on Windows, Mac, and Linux

## 📁 Project Structure

```
Time series & category charts/
│
├── time_category_charts_windows.py   # Main script
├── sales_timeseries.csv              # Input data
│
├── outputs/                          # Generated files
│   ├── week2_dashboard.png          # Visual dashboard (300 DPI)
│   └── week2_summary.txt            # Summary report
│
└── README.md                         # This file
```

## 🚀 Quick Start

### Prerequisites

```bash
pip install pandas matplotlib numpy
```

### Installation

1. **Download the script** and CSV file
2. **Place files** in the same folder:
   ```
   your-folder/
   ├── time_category_charts_windows.py
   └── sales_timeseries.csv
   ```

3. **Run the script**:
   ```bash
   python time_category_charts_windows.py
   ```

### Alternative Setup

You can also organize files with a `data` folder:
```
your-folder/
├── time_category_charts_windows.py
└── data/
    └── sales_timeseries.csv
```

## 📊 Input Data Format

Your CSV file should have these columns:

| Column   | Type   | Description           |
|----------|--------|-----------------------|
| Date     | Date   | YYYY-MM format        |
| Product  | String | Product ID            |
| Category | String | Product category      |
| Region   | String | Sales region          |
| Sales    | Number | Sales amount ($)      |

**Example:**
```csv
Date,Product,Category,Region,Sales
2025-01,P001,Electronics,West,45000
2025-01,P002,Clothing,West,32000
2025-02,P001,Electronics,West,52000
```

## 📈 Output Files

### 1. Dashboard (week2_dashboard.png)

A 2x2 grid dashboard containing:

**Top Row:**
- **Chart 1**: Monthly Sales Trend (Line chart with markers)
- **Chart 2**: Quarterly Sales Aggregation (Colored bar chart with labels)

**Bottom Row:**
- **Chart 3**: Sales by Category (Horizontal bar chart)
- **Chart 4**: Category Market Share (Pie chart with percentages)

**Specifications:**
- Resolution: 300 DPI
- Size: 16x12 inches
- Format: PNG
- Color scheme: Professional gradient colors

### 2. Summary Report (week2_summary.txt)

A concise text report containing:
- Generation timestamp
- Total records processed
- Key metrics:
  - Total sales
  - Top-performing category
  - Peak quarter
- Chart summary

## 🎨 Customization

### Change Colors

Edit the color definitions in the script:

```python
# Line chart color
color='#00d2d3'  # Turquoise

# Bar chart colors
colors = ['#ff6b6b', '#4ecdc4']  # Red, Teal

# Category bar color
color='#6c5ce7'  # Purple

# Pie chart colors
pie_colors = ['#ff6b6b', '#4ecdc4', '#45b7d1']
```

### Adjust Chart Size

```python
# Dashboard size (width, height in inches)
figsize=(16, 12)

# Font sizes
fontsize=16  # Title
fontsize=13  # Axis labels
fontsize=12  # Data labels
```

### Modify Output Path

```python
# Change output folder name
os.makedirs('my_outputs', exist_ok=True)

# Change file names
png_path = os.path.join('my_outputs', 'my_dashboard.png')
txt_path = os.path.join('my_outputs', 'my_summary.txt')
```

## 🛠️ Troubleshooting

### CSV File Not Found

**Error:**
```
❌ ERROR: CSV file not found!
```

**Solution:**
1. Check that `sales_timeseries.csv` is in the same folder as the script
2. Or place it in a `data` subfolder
3. Verify the filename matches exactly (case-sensitive on Linux/Mac)

### Missing Dependencies

**Error:**
```
ModuleNotFoundError: No module named 'pandas'
```

**Solution:**
```bash
pip install pandas matplotlib numpy
```

### Import Errors on Mac

**Error:**
```
ImportError: Cannot load backend 'TkAgg'
```

**Solution:**
Add this before importing matplotlib:
```python
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
```

## 📋 Sample Output

**Console Output:**
```
🚀 SYNTEXHUB WEEK 2 - TIME SERIES & CATEGORY CHARTS
======================================================================

📊 1. AUTO-CREATING OUTPUTS FOLDER & LOADING DATA
✅ Found CSV at: sales_timeseries.csv
✅ Loaded 16 records
✅ Dashboard saved: outputs\week2_dashboard.png

📄 2. CREATING SHORT SUMMARY REPORT
✅ Short summary saved: outputs\week2_summary.txt
✅ VERIFIED: Text file exists (386 bytes)

🎉 WEEK 2 PROJECT COMPLETE!
📁 outputs/ folder contains:
   • week2_dashboard.png
   • week2_summary.txt
```

**Summary Report (week2_summary.txt):**
```
Time series & category charts - Summary
=======================================
Generated: 2026-02-08 12:30 IST
Records: 16 | Period: 2025 Q1-Q2

KEY RESULTS:
• Total Sales:     $748,000
• Top Category:    Electronics
• Peak Quarter:    Q1

CHARTS: 4 generated (line/bar/pie)
PNG: week2_dashboard.png (300 DPI)

Syntecxhub Week 2 Complete!
=======================================
```

## 🔧 Technical Details

### Dependencies

| Package    | Version | Purpose                    |
|------------|---------|----------------------------|
| pandas     | ≥1.0    | Data manipulation          |
| matplotlib | ≥3.0    | Chart generation           |
| numpy      | ≥1.18   | Numerical operations       |

### Performance

- **Processing Time**: < 2 seconds for 1000 records
- **Memory Usage**: ~50 MB
- **Output Size**: ~400-500 KB PNG

### Compatibility

- ✅ Python 3.7+
- ✅ Windows 10/11
- ✅ macOS 10.14+
- ✅ Linux (Ubuntu 18.04+)

## 📝 License

This project is part of the Syntecxhub training program.

## 🤝 Contributing

To extend this project:

1. **Add new chart types**: Scatter plots, heatmaps, etc.
2. **Include more metrics**: Growth rates, forecasting
3. **Export to PDF**: Use `matplotlib.backends.backend_pdf`
4. **Add interactivity**: Use Plotly instead of Matplotlib

## 📞 Support

If you encounter issues:

1. Check the **Troubleshooting** section above
2. Verify your Python version: `python --version`
3. Ensure all dependencies are installed: `pip list`
4. Check file permissions for the outputs folder

## 🎓 Learning Outcomes

By completing this project, you will:

- ✅ Master pandas for data aggregation
- ✅ Create professional multi-chart dashboards
- ✅ Handle time series data transformations
- ✅ Generate automated reports
- ✅ Write production-ready Python code

## 📚 Additional Resources

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)
- [Python datetime Guide](https://docs.python.org/3/library/datetime.html)

---

**Project:** Syntecxhub Week 2  
**Topic:** Time Series & Category Charts  
**Status:** ✅ Complete  
**Last Updated:** February 2026