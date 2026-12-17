# Week 4 Capstone – End-to-End Sales Analysis

This capstone completes the Week 4 course and practice requirements: exploratory data analysis, regression to predict sales, business dashboards, stakeholder insights and a final report.

## Dataset
The provided Sample data workbook contains 700 rows and 16 columns, covering 2013–2014. There are 53 missing values in Discount Band; these are retained as the explicit category "Not Specified". No duplicate rows were detected.

## Key results
- Total Sales: 118,726,350.26
- Total Profit: 16,893,702.26
- Units Sold: 1,125,806
- Profit margin: approximately 14.23%
- Highest-sales country: United States of America
- Highest-sales product: Paseo

## Regression
A Random Forest regression baseline predicts Sales using Segment, Country, Product, Discount Band, Units Sold, Manufacturing Price, Sale Price and time features. Sales-derived fields (Gross Sales, Discounts, COGS, Profit) are excluded to reduce target leakage.
- MAE: 11,232.81
- RMSE: 29,221.52
- R²: 0.9846

This is a random train/test split baseline; validate chronologically before using forecasts for operational decisions.

## Project structure
- `data/`: original workbook and cleaned CSV.
- `notebooks/week4_sales_capstone.ipynb`: EDA, visual analysis and regression.
- `src/capstone_analysis.py`: reproducible Python pipeline.
- `outputs/Week_4_Sales_Dashboard.xlsx`: Excel dashboard and analysis tabs.
- `outputs/`: business summaries and visualizations.
- `report/Week_4_Stakeholder_Report.pdf`: stakeholder findings and recommendations.
- `powerbi/`: dashboard-ready data and Power BI build guide.

## Run
```bash
pip install -r requirements.txt
python src/capstone_analysis.py
```
Open the notebook with Jupyter and run the cells from top to bottom.

## Power BI
A native Power BI `.pbix` must be saved from Power BI Desktop. See `powerbi/PowerBI_Model_Guide.md` for import steps, DAX measures, slicers and suggested visuals. The Excel dashboard is included as an immediately viewable companion.
