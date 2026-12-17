# Stakeholder Summary – Week 4 Sales Capstone

## Executive summary
The 700-row dataset records total sales of 118,726,350.26 and total profit of 16,893,702.26 across five countries, six products and five segments during 2013–2014.

## Key findings
- United States of America recorded the highest aggregate sales (25.03 million).
- Paseo is the leading product by sales.
- France is the largest contributor to profit (approximately 3.78 million).
- 53 Discount Band values are missing; they were explicitly labeled Not Specified and records were retained.
- Negative-profit records exist and warrant a margin review.

## Model
A Random Forest regression baseline predicts Sales from product, market, segment, price, units and date-related features. Sales-derived predictors were excluded to avoid direct target leakage. A random 80/20 split produced MAE 11,232.81, RMSE 29,221.52 and R² 0.9846. This is an initial benchmark, not an out-of-time forecast; validate with a chronological holdout before deployment.

## Recommendations
1. Monitor profit and margin alongside revenue in every dashboard view.
2. Investigate transactions with negative profit and high discounting.
3. Prioritize country and product combinations with both strong sales and healthy margin.
4. Use Year, Country, Segment, Product and Discount Band filters to make the dashboard actionable.
