# Retail Chips Sales Analysis

A learning project by Abiya Rajan using the QVI retail chips dataset.

## Dataset

- 264,834 transaction rows
- 12 columns
- Customer loyalty card, date, store, transaction, product, quantity, total sales, pack size, brand, lifestage, and premium-customer segment
- No missing values were reported in the notebook
- Product quantity ranges from 1 to 5, so there were no rows with quantity 200

## Summary from notebook

- Average quantity per row: 1.91 packs
- Average sales value per row: 7.30
- Approximate total sales from the reported mean: 1,933,115.00
- Average pack size: 182.43g
- Median pack size: 170g
- Stores range from 1 to 272

## Questions this project can answer

- Which brands and pack sizes sell most?
- Which customer lifestages spend most?
- How do Budget, Mainstream, and Premium customers differ?
- Which stores perform best?
- How do sales change by month?

## Honest limitation

The original `QVI_data.csv` is not included in GitHub yet. The summary above comes from the notebook outputs. Segment-level results should be calculated only after the original dataset is available.

## Rebuilding steps

1. Convert dates correctly.
2. Check duplicates and missing values.
3. Group sales by brand, pack size, lifestage, and premium segment.
4. Compare customer count, transactions, quantity, and average spend.
5. Explain findings and recommendations in simple business language.
