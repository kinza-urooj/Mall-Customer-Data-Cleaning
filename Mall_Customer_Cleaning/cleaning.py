# ==========================================================
# MALL CUSTOMER DATA CLEANING + VISUALIZATION PROJECT
# ==========================================================

import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

# ==========================================================
# 1. LOAD DATASET
# ==========================================================

file_path = "data/mall_customers.csv"

df = pd.read_csv(file_path)

print("\nDataset Loaded Successfully!")
print("Original Shape:", df.shape)

original_rows = len(df)
original_columns = len(df.columns)


# ==========================================================
# 2. INITIAL INSPECTION
# ==========================================================

print("\n========== INITIAL INSPECTION ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nLast 5 Rows:")
print(df.tail())

print("\nColumn Names:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

print("\nDataset Information:")
df.info()


# ==========================================================
# 3. CHECK MISSING VALUES
# ==========================================================

print("\n========== MISSING VALUES ==========")

print("\nMissing Values Per Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())


# ==========================================================
# 4. CHECK AND REMOVE DUPLICATES
# ==========================================================

print("\n========== DUPLICATES ==========")

duplicate_count = df.duplicated().sum()

print("Duplicate Rows:", duplicate_count)

df = df.drop_duplicates()

print("Duplicates Removed:", duplicate_count)


# ==========================================================
# 5. CLEAN COLUMN NAMES
# ==========================================================

print("\n========== CLEAN COLUMN NAMES ==========")

df.columns = df.columns.str.strip()

# Rename columns into clear names
column_mapping = {
    "CustomerID": "customerid",
    "Customer ID": "customerid",
    "Gender": "gender",
    "Age": "age",
    "Annual Income (k$)": "annual_income_k",
    "Annual Income (k)": "annual_income_k",
    "Spending Score (1-100)": "spending_score_1_100"
}

df = df.rename(columns=column_mapping)

# Clean any remaining column names
df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_")
    .str.replace("(", "", regex=False)
    .str.replace(")", "", regex=False)
    .str.replace("$", "", regex=False)
    .str.replace("-", "_")
    .str.lower()
)

print("Cleaned Column Names:")
print(df.columns.tolist())


# ==========================================================
# 6. CLEAN TEXT VALUES
# ==========================================================

print("\n========== TEXT CLEANING ==========")

if "gender" in df.columns:

    df["gender"] = df["gender"].astype("string")

    df["gender"] = df["gender"].str.strip()

    df["gender"] = df["gender"].str.capitalize()

    df["gender"] = df["gender"].replace({
        "M": "Male",
        "F": "Female",
        "Man": "Male",
        "Woman": "Female"
    })

    print("\nGender Values:")
    print(df["gender"].unique())


# ==========================================================
# 7. HANDLE MISSING VALUES
# ==========================================================

print("\n========== HANDLE MISSING VALUES ==========")

print("\nMissing Values Before:")
print(df.isnull().sum())

# Fill numerical values with median
numeric_columns = df.select_dtypes(include="number").columns

for column in numeric_columns:

    if column != "customerid" and df[column].isnull().sum() > 0:

        median_value = df[column].median()

        df[column] = df[column].fillna(median_value)

# Fill categorical values with Unknown
categorical_columns = df.select_dtypes(
    include=["object", "string", "category"]
).columns

for column in categorical_columns:

    if df[column].isnull().sum() > 0:

        df[column] = df[column].fillna("Unknown")

print("\nMissing Values After:")
print(df.isnull().sum())


# ==========================================================
# 8. CHECK INVALID VALUES
# ==========================================================

print("\n========== INVALID VALUES ==========")

invalid_age_count = 0
invalid_income_count = 0
invalid_score_count = 0

# Check age
if "age" in df.columns:

    invalid_age = df[
        (df["age"] <= 0) |
        (df["age"] > 100)
    ]

    invalid_age_count = len(invalid_age)

    print("\nInvalid Age Records:")
    print(invalid_age)

    print("Invalid Age Count:", invalid_age_count)


# Check income
if "annual_income_k" in df.columns:

    invalid_income = df[
        df["annual_income_k"] <= 0
    ]

    invalid_income_count = len(invalid_income)

    print("\nInvalid Income Records:")
    print(invalid_income)

    print("Invalid Income Count:", invalid_income_count)


# Check spending score
if "spending_score_1_100" in df.columns:

    invalid_score = df[
        (df["spending_score_1_100"] < 1) |
        (df["spending_score_1_100"] > 100)
    ]

    invalid_score_count = len(invalid_score)

    print("\nInvalid Spending Score Records:")
    print(invalid_score)

    print("Invalid Score Count:", invalid_score_count)


# ==========================================================
# 9. OUTLIER DETECTION USING IQR
# ==========================================================

print("\n========== OUTLIER DETECTION ==========")

numeric_columns = df.select_dtypes(include="number").columns

outlier_summary = {}

for column in numeric_columns:

    Q1 = df[column].quantile(0.25)

    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - (1.5 * IQR)

    upper_limit = Q3 + (1.5 * IQR)

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    outlier_summary[column] = len(outliers)

    print(f"\nColumn: {column}")
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Outlier Count:", len(outliers))
    print(outliers)

# Outliers are detected but not automatically removed.


# ==========================================================
# 10. CORRECT DATA TYPES
# ==========================================================

print("\n========== DATA TYPE CORRECTION ==========")

numeric_columns = [
    "customerid",
    "age",
    "annual_income_k",
    "spending_score_1_100"
]

for column in numeric_columns:

    if column in df.columns:

        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

# Convert numerical columns to integer
integer_columns = [
    "customerid",
    "age",
    "annual_income_k",
    "spending_score_1_100"
]

for column in integer_columns:

    if column in df.columns:

        df[column] = df[column].astype("Int64")

print("\nUpdated Data Types:")
print(df.dtypes)


# ==========================================================
# 11. FINAL VALIDATION
# ==========================================================

print("\n========== FINAL VALIDATION ==========")

print("\nFinal Shape:")
print(df.shape)

print("\nFinal Missing Values:")
print(df.isnull().sum())

print("\nFinal Duplicate Count:")
print(df.duplicated().sum())

print("\nFinal Data Types:")
print(df.dtypes)

print("\nFinal Dataset Preview:")
print(df.head())


# ==========================================================
# 12. SAVE CLEANED CSV
# ==========================================================

os.makedirs("data", exist_ok=True)

csv_output = "data/cleaned_mall_customers.csv"

df.to_csv(csv_output, index=False)

print("\nCleaned CSV Saved:")
print(csv_output)


# ==========================================================
# 13. SAVE CLEANED JSON
# ==========================================================

json_output = "data/cleaned_mall_customers.json"

df.to_json(
    json_output,
    orient="records",
    indent=4
)

print("\nCleaned JSON Saved:")
print(json_output)


# ==========================================================
# 14. CREATE CLEANING REPORT
# ==========================================================

report = {
    "original_rows": original_rows,
    "original_columns": original_columns,
    "final_rows": len(df),
    "final_columns": len(df.columns),
    "duplicates_removed": int(duplicate_count),
    "missing_values_remaining": int(df.isnull().sum().sum()),
    "final_duplicates": int(df.duplicated().sum()),
    "invalid_age_records": invalid_age_count,
    "invalid_income_records": invalid_income_count,
    "invalid_spending_score_records": invalid_score_count,
    "cleaning_status": "Completed"
}

report_df = pd.DataFrame([report])

report_output = "data/cleaning_report.csv"

report_df.to_csv(report_output, index=False)

print("\n========== CLEANING REPORT ==========")
print(report_df)

print("\nCleaning Report Saved:")
print(report_output)


# ==========================================================
# 15. VISUALIZATION SETTINGS
# ==========================================================

print("\n========== CREATING VISUALIZATIONS ==========")

sns.set_theme(style="whitegrid", palette="Set2")

# Create visualization folder
visualization_folder = "data/visualizations"

os.makedirs(visualization_folder, exist_ok=True)


# ==========================================================
# 16. GENDER DISTRIBUTION
# ==========================================================

if "gender" in df.columns:

    plt.figure(figsize=(8, 6))

    gender_counts = df["gender"].value_counts()

    plt.pie(
        gender_counts,
        labels=gender_counts.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"edgecolor": "white", "linewidth": 2}
    )

    plt.title("Customer Gender Distribution", fontsize=16)

    plt.tight_layout()

    plt.savefig(
        f"{visualization_folder}/gender_distribution.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ==========================================================
# 17. AGE DISTRIBUTION
# ==========================================================

if "age" in df.columns:

    plt.figure(figsize=(9, 6))

    sns.histplot(
        data=df,
        x="age",
        bins=15,
        kde=True
    )

    plt.title("Customer Age Distribution", fontsize=16)

    plt.xlabel("Age")

    plt.ylabel("Number of Customers")

    plt.tight_layout()

    plt.savefig(
        f"{visualization_folder}/age_distribution.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ==========================================================
# 18. ANNUAL INCOME DISTRIBUTION
# ==========================================================

if "annual_income_k" in df.columns:

    plt.figure(figsize=(9, 6))

    sns.histplot(
        data=df,
        x="annual_income_k",
        bins=15,
        kde=True
    )

    plt.title("Annual Income Distribution", fontsize=16)

    plt.xlabel("Annual Income (Thousands)")

    plt.ylabel("Number of Customers")

    plt.tight_layout()

    plt.savefig(
        f"{visualization_folder}/income_distribution.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ==========================================================
# 19. SPENDING SCORE DISTRIBUTION
# ==========================================================

if "spending_score_1_100" in df.columns:

    plt.figure(figsize=(9, 6))

    sns.histplot(
        data=df,
        x="spending_score_1_100",
        bins=15,
        kde=True
    )

    plt.title("Customer Spending Score Distribution", fontsize=16)

    plt.xlabel("Spending Score (1-100)")

    plt.ylabel("Number of Customers")

    plt.tight_layout()

    plt.savefig(
        f"{visualization_folder}/spending_score_distribution.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ==========================================================
# 20. INCOME VS SPENDING SCORE
# ==========================================================

if (
    "annual_income_k" in df.columns
    and "spending_score_1_100" in df.columns
):

    plt.figure(figsize=(10, 7))

    sns.scatterplot(
        data=df,
        x="annual_income_k",
        y="spending_score_1_100",
        hue="gender" if "gender" in df.columns else None,
        s=100,
        alpha=0.8
    )

    plt.title(
        "Annual Income vs Spending Score",
        fontsize=16
    )

    plt.xlabel("Annual Income (Thousands)")

    plt.ylabel("Spending Score (1-100)")

    plt.tight_layout()

    plt.savefig(
        f"{visualization_folder}/income_vs_spending.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ==========================================================
# 21. OUTLIER BOXPLOTS
# ==========================================================

boxplot_columns = [
    column for column in [
        "age",
        "annual_income_k",
        "spending_score_1_100"
    ]
    if column in df.columns
]

if boxplot_columns:

    plt.figure(figsize=(10, 6))

    sns.boxplot(
        data=df[boxplot_columns]
    )

    plt.title("Outlier Detection - Boxplot", fontsize=16)

    plt.xticks(rotation=15)

    plt.tight_layout()

    plt.savefig(
        f"{visualization_folder}/outlier_boxplot.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ==========================================================
# 22. COMPLETE PROFESSIONAL DASHBOARD
# ==========================================================

fig, axes = plt.subplots(
    2, 3,
    figsize=(18, 11)
)

fig.suptitle(
    "Mall Customer Data Cleaning Dashboard",
    fontsize=22,
    fontweight="bold",
    y=0.98
)

# Dashboard chart 1: Gender
if "gender" in df.columns:

    gender_counts = df["gender"].value_counts()

    axes[0, 0].pie(
        gender_counts,
        labels=gender_counts.index,
        autopct="%1.1f%%",
        startangle=90
    )

    axes[0, 0].set_title("Gender Distribution")


# Dashboard chart 2: Age
if "age" in df.columns:

    sns.histplot(
        data=df,
        x="age",
        bins=15,
        kde=True,
        ax=axes[0, 1]
    )

    axes[0, 1].set_title("Age Distribution")


# Dashboard chart 3: Income
if "annual_income_k" in df.columns:

    sns.histplot(
        data=df,
        x="annual_income_k",
        bins=15,
        kde=True,
        ax=axes[0, 2]
    )

    axes[0, 2].set_title("Annual Income Distribution")


# Dashboard chart 4: Spending score
if "spending_score_1_100" in df.columns:

    sns.histplot(
        data=df,
        x="spending_score_1_100",
        bins=15,
        kde=True,
        ax=axes[1, 0]
    )

    axes[1, 0].set_title("Spending Score Distribution")


# Dashboard chart 5: Scatter plot
if (
    "annual_income_k" in df.columns
    and "spending_score_1_100" in df.columns
):

    sns.scatterplot(
        data=df,
        x="annual_income_k",
        y="spending_score_1_100",
        hue="gender" if "gender" in df.columns else None,
        s=60,
        ax=axes[1, 1]
    )

    axes[1, 1].set_title("Income vs Spending Score")


# Dashboard chart 6: Boxplot
if boxplot_columns:

    sns.boxplot(
        data=df[boxplot_columns],
        ax=axes[1, 2]
    )

    axes[1, 2].set_title("Outlier Comparison")

    axes[1, 2].tick_params(axis="x", rotation=15)


# Dashboard layout
plt.tight_layout(rect=[0, 0, 1, 0.95])

dashboard_output = "data/visualizations/cleaning_dashboard.png"

plt.savefig(
    dashboard_output,
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nProfessional Dashboard Saved:")
print(dashboard_output)


# ==========================================================
# 23. FINAL PROJECT MESSAGE
# ==========================================================

print("\n========================================")
print("DATA CLEANING COMPLETED SUCCESSFULLY!")
print("========================================")

print("\nGenerated Files:")

print("1. cleaned_mall_customers.csv")

print("2. cleaned_mall_customers.json")

print("3. cleaning_report.csv")

print("4. gender_distribution.png")

print("5. age_distribution.png")

print("6. income_distribution.png")

print("7. spending_score_distribution.png")

print("8. income_vs_spending.png")

print("9. outlier_boxplot.png")

print("10. cleaning_dashboard.png")

print("\nAll files are saved inside the data folder!")