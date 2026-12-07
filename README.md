# Retail Demand Forecasting & Inventory Optimization System

## Project Overview

This project develops a machine learning-based retail demand forecasting and inventory optimization system. It analyzes historical sales data, predicts future product demand, and generates inventory recommendations to support better stock management and reduce unnecessary ordering.

The project combines Python, Machine Learning, and Power BI to transform historical retail sales data into actionable business insights.

## Project Objectives

- Analyze historical retail sales across multiple stores and products.
- Perform data cleaning and exploratory data analysis (EDA).
- Engineer time-series features for demand prediction.
- Train and compare multiple machine learning models.
- Generate 7-day demand forecasts.
- Calculate inventory metrics, including safety stock and reorder points.
- Compare historical-based and ML-based inventory recommendations.
- Develop an interactive Power BI dashboard.

## Dataset

**Dataset:** Store Item Demand Forecasting

The dataset contains historical daily sales records.

| Attribute | Details |
|---|---|
| Total Records | 913,000 |
| Stores | 10 |
| Items | 50 |
| Columns | 4 |
| Date Range | 2013–2017 |
| Features | Date, Store, Item, Sales |

The dataset contains 500 unique store-item combinations.

## Technologies Used

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy
- **Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Model Saving:** Joblib
- **Business Intelligence:** Microsoft Power BI
- **Development Environment:** Jupyter Notebook, VS Code

## Machine Learning Models

Three regression models were trained and evaluated:

1. Random Forest Regressor
2. Gradient Boosting Regressor
3. Decision Tree Regressor

### Model Performance

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Random Forest | 6.2600 | 8.1562 | 0.93318 |
| Gradient Boosting | 6.4274 | 8.3883 | 0.92932 |
| Decision Tree | 6.8053 | 9.0101 | 0.91846 |

**Best Performing Model: Random Forest Regressor**

Random Forest achieved the lowest MAE and RMSE and the highest R² score among the evaluated models.

## Demand Forecasting

The selected Random Forest model was used to generate a 7-day demand forecast for all 500 store-item combinations.

Forecast period: January 1–7, 2018.

## Inventory Optimization

The system calculates inventory recommendations using:

- Average Daily Demand
- Forecasted Daily Demand
- Demand Standard Deviation
- Safety Stock
- Reorder Point
- Target Stock
- Recommended Order Quantity

The inventory simulation uses an assumed 7-day lead time, a 95% service level, and a 14-day target stock coverage.

### Historical vs ML-Based Comparison

| Metric | Historical-Based | ML-Based |
|---|---:|---:|
| Items Requiring Reorder | 204 | 178 |
| Total Recommended Order Quantity | 104,698 | 82,453 |

In this simulation, the ML-based method recommended 22,245 fewer units than the historical-based method.

This comparison represents simulated inventory recommendations, not verified real-world cost savings.

## Power BI Dashboard

The project includes a five-page Power BI dashboard:

1. Retail Demand Forecasting & Inventory Optimization Dashboard
2. Historical vs ML-Based Inventory Comparison
3. Demand Forecasting & Sales Analysis
4. Forecast & Inventory Optimization Analysis
5. Model Performance Analysis

The dashboard provides interactive visualizations, KPI cards, sales trends, demand forecasts, inventory status, and model comparisons.

## Project Structure


Retail Demand Forecasting & Inventory Optimization/
│
├── data/
│   ├── raw/
│   │   └── train.csv
│   │
│   └── processed/
│       ├── inventry_comparison_summary.csv
│       ├── inventry_method_comparison.csv
│       ├── inventry_optimization_result.csv
│       ├── ml_inventry_optimization_result.csv
│       └── store_inventry_summary.csv
│
├── notebooks/
│   ├── 01_data_analysis.ipynb
│   └── 02_inventry_optimization.ipynb
│
├── reports/
│   └── eda_findings.md
│
├── models/
│   └── random_forest_model.pkl
│
├── src/
│
├── Dashboard/
│   ├── Retail_Dashboard.pbix
│   └── Retail_Dashboard.pdf
│
├── README.md
└── requirements.txt


*Note: The structure above describes the main project organization. Adjust filenames if your actual folder structure differs.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd retail-demand-forecasting-inventory-optimization
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Notebooks

Open the project in Jupyter Notebook or VS Code and execute the notebooks in the appropriate order.

## Important Limitations

- The original dataset contains sales records, not actual inventory stock.
- Current stock values are simulated for inventory optimization.
- Lead time, service level, and target stock coverage are assumed parameters.
- The 2018 forecast is a synthetic continuation of the historical dataset.
- Actual observed 2018 sales were not available for forecast validation.
- The 2017 model evaluation uses actual previous-day sales for sequential one-step-ahead predictions.

These assumptions should be considered when interpreting the inventory recommendations.

## Key Learning Outcomes

- Time-series feature engineering
- Exploratory data analysis
- Regression model development and evaluation
- Demand forecasting
- Inventory optimization concepts
- Power BI dashboard development
- Translating machine learning results into business insights

## Author

**Atta Ullah**  
BS Data Science Student | Government College University Faisalabad

- GitHub: https://github.com/AttaUllahHub
- LinkedIn: https://www.linkedin.com/in/attaullahds

---

**If you find this project useful, feel free to explore the repository and connect with me.**