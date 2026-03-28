# Global Logistics Power BI Portfolio Project

## Project Overview
The **Global Logistics** project is a comprehensive tracking dashboard designed to monitor logistics performance across key global warehouses (Kerala, Tokyo, Berlin). Leveraging a synthetic dataset spanning recent historical data, this project tracks critical operational metrics including shipping costs, revenue, and delivery statuses for high-tech products like AI Chips and Sensors. The dashboard provides actionable insights into supply chain efficiency and profitability.

## Dark Mode Design Guide
This dashboard leverages a premium **Dark Mode UI** using a 'Soft Charcoal' (`#1A1C1E`) background paired with 'Off-White' (`#E1E1E1`) text to reduce eye strain and improve readability during prolonged use.

To ensure critical data points quickly grab the user's attention, we utilize high-contrast accent colors:
- **Vibrant Cyan (`#00E5FF`)** for primary highlights, KPIs, and positive trends.
- **Electric Purple (`#BF5AF2`)** for secondary metrics and comparative visual categories.

These brilliant neon hues pop against the dark canvas, creating a strong visual hierarchy that instantly guides the focus to the most important metrics (e.g., revenue, on-time delivery tracking) without overwhelming the overall aesthetic.

## DAX Formulas

Below are the core DAX measures created for this portfolio piece:

### On-Time Delivery %
Calculates the percentage of orders successfully delivered out of all completed or delayed orders, ignoring cancelled items.
```dax
On-Time Delivery % = 
DIVIDE(
    CALCULATE(
        COUNT('LogisticsData'[Order_ID]),
        'LogisticsData'[Status] = "Delivered"
    ),
    CALCULATE(
        COUNT('LogisticsData'[Order_ID]),
        'LogisticsData'[Status] IN {"Delivered", "Delayed"}
    ),
    0
)
```

### Total Profit
Calculates the overall profit by subtracting shipping costs from gross revenue.
```dax
Total Profit = SUM('LogisticsData'[Revenue]) - SUM('LogisticsData'[Shipping_Cost])
```
