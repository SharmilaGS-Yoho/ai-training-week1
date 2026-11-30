# Employee Data Analysis

## Project Overview
This project focuses on analyzing employee data using Python and Pandas. The objective is to understand employee attrition and identify factors that may influence employee turnover.

## Dataset
**IBM HR Analytics Employee Attrition Dataset**

- Total records: 1,470
- Total columns: 35
- File format: CSV

Dataset source: [GitHub – IBM HR Analytics Dataset](https://github.com/mragpavank/ibm-hr-analytics-attrition-dataset)

The dataset is fictional and intended for analytics practice.

## Technologies Used
- Python
- Pandas
- Jupyter Notebook
- Git
- GitHub

## Project Structure
```text
Employee-Data-Analysis/
├── data/
│   └── WA_Fn-UseC_-HR-Employee-Attrition.csv
├── notebooks/
│   └── employee_analysis.ipynb
├── .gitignore
└── README.md
```

## Initial Data Analysis
The following operations were performed:

1. Loaded the CSV dataset using Pandas.
2. Checked dataset dimensions using `shape`.
3. Inspected columns and data types using `info()`.
4. Generated statistical summaries using `describe()`.
5. Checked missing values using `isna().sum()`.
6. Checked duplicate records using `duplicated().sum()`.

## Business Questions
1. Which department has the highest employee attrition?
2. Does working overtime increase employee attrition?
3. Which job roles have the highest employee turnover?
4. Does job satisfaction affect employee attrition?
5. Is there a relationship between employee age and attrition?

## Notebook
`notebooks/employee_analysis.ipynb`

Contains the initial dataset loading, summary, and business questions.

## Project Status
Initial data exploration completed. Further analysis and visualization will be performed in upcoming stages.