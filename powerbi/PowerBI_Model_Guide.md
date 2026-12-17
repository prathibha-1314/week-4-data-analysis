# Power BI Dashboard Build Guide

A native PBIX file must be created and saved in Power BI Desktop.

## Import
Get Data → Excel → select `data/Sample data (1).xlsx`, choose Sheet1 and Load.

## DAX measures
```DAX
Total Sales = SUM('Sheet1'[Sales])
Total Profit = SUM('Sheet1'[Profit])
Units Sold = SUM('Sheet1'[Units Sold])
Profit Margin = DIVIDE([Total Profit], [Total Sales])
Discount Amount = SUM('Sheet1'[Discounts])
Gross Sales = SUM('Sheet1'[Gross Sales])
```

## Dashboard layout
- KPI cards: Total Sales, Total Profit, Units Sold, Profit Margin.
- Bar charts: Sales by Country and Sales by Product.
- Line chart: Sales by Month Number, legend Year.
- Stacked column: Sales by Segment and Discount Band.
- Slicers: Year, Country, Segment, Product and Discount Band.

Save the Power BI Desktop file as `Week_4_Sales_Dashboard.pbix` in this folder.
