# Week 2 – Day 4: Data Cleaning Report

## 1. Dataset Overview

- Dataset: NYC Taxi Dataset
- Original Records: 6,433
- Original Columns: 14
- Final Records: 6,433
- Final Columns: 14

## 2. Initial Data Quality Assessment

| Quality Issue | Initial Result |
|---|---:|
| Missing Values | 186 |
| Duplicate Rows | 0 |
| Numeric Columns with Missing Values | 0 |
| Categorical Columns with Missing Values | 5 |

## 3. Missing Value Treatment

| Column | Missing Values | Treatment |
|---|---:|---|
| payment | 44 | Mode imputation (credit card) |
| pickup_zone | 26 | Replaced with Unknown |
| dropoff_zone | 45 | Replaced with Unknown |
| pickup_borough | 26 | Replaced with Unknown |
| dropoff_borough | 45 | Replaced with Unknown |

Mean, median, mode and forward-fill methods were demonstrated separately using sample data. Mean and median were not applied to the actual dataset because its numerical columns had no missing values.

## 4. Duplicate Handling

- Initial duplicate rows: 0
- Duplicate rows removed: 0

No duplicate removal was necessary.

## 5. Outlier Detection and Treatment

Outliers were identified using the Interquartile Range (IQR) method.

IQR = Q3 - Q1

Lower Limit = Q1 - 1.5 × IQR

Upper Limit = Q3 + 1.5 × IQR

| Column | Detected Outliers | Treatment |
|---|---:|---|
| passengers | 540 | Retained |
| distance | 734 | Capped |
| fare | 592 | Capped |
| tip | 280 | Capped |
| tolls | 350 | Retained |
| total | 600 | Retained |

Distance, fare and tip were capped using their calculated IQR limits.

Passenger and total values were retained to avoid unnecessary changes to potentially valid records. Tolls were retained because its IQR was zero, making the standard IQR rule unsuitable for this column.

## 6. String Standardisation

The following categorical columns were standardised:

- color
- payment
- pickup_zone
- dropoff_zone
- pickup_borough
- dropoff_borough

Applied:
- Removed leading and trailing whitespace.
- Converted string values to lowercase.
- Preserved Unknown labels for missing location information.

## 7. Before and After Comparison

| Quality Metric | Before | After |
|---|---:|---:|
| Total Records | 6,433 | 6,433 |
| Total Columns | 14 | 14 |
| Missing Values | 186 | 0 |
| Duplicate Rows | 0 | 0 |
| Distance IQR Outliers | 734 | 0 |
| Fare IQR Outliers | 592 | 0 |
| Tip IQR Outliers | 280 | 0 |

## 8. Final Conclusion

The NYC Taxi dataset was successfully cleaned by handling missing values, detecting and treating selected outliers, and standardising categorical values.

The final dataset contains 6,433 records and 14 columns, with no missing values or duplicate rows.

The cleaned dataset was exported as `cleaned_dataset.csv` for further analysis.

## 9. Tools Used

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Visual Studio Code
- IQR statistical method