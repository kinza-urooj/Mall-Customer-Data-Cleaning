# Mall Customer Data Cleaning & Visualization

## Project Overview
This project focuses on cleaning, validating, and visualizing the Mall Customers dataset using Python. It demonstrates a practical data-cleaning workflow on a small dataset.

## Objectives
- Inspect dataset structure and data types
- Identify missing values
- Detect and remove duplicate records
- Standardize column names and text values
- Check invalid values
- Detect outliers using the IQR method
- Validate cleaned data
- Export cleaned data in CSV and JSON formats
- Create visualizations and a dashboard

## Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn

## Dataset
Mall Customers dataset from Kaggle.

Dataset source: https://www.kaggle.com/datasets/shwetabh123/mall-customers

## Visualizations
- Gender distribution
- Age distribution
- Annual income distribution
- Spending score distribution
- Income vs. spending score
- Outlier boxplot
- Combined cleaning dashboard

## Output Files
- `cleaned_mall_customers.csv`
- `cleaned_mall_customers.json`
- `cleaning_report.csv`
- Visualization PNG files

## How to Run

1. Download the dataset from Kaggle.
2. Place the original CSV inside the `data` folder.
3. Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

4. Run the project:

```bash
python cleaning.py
```

## Purpose
This project is created for learning and practicing Python data cleaning, data validation, and exploratory visualization.

**Note:** Outliers are identified for review and are not automatically removed, because unusual values may represent valid observations.
