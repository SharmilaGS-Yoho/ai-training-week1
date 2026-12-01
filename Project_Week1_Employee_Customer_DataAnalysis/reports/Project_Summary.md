# Employee / Customer Data Analysis – Project Summary

## 1. Problem Statement

The objective of this project is to analyse employee data to understand workforce characteristics, salary patterns, employee attrition, and factors associated with employees leaving the organization. The analysis aims to identify useful insights that can support better employee retention and workforce planning.

## 2. Dataset Description

- Dataset: IBM HR Analytics Employee Attrition
- Total records:1,470 employees
- Total columns: 35
- Data cleaning: Missing values and duplicate records were checked. The cleaned dataset contains 0 missing values and 0 duplicate rows.
- Tools used: Python, Pandas, NumPy, Matplotlib and Jupyter Notebook.

## 3. Three Key Insights

1. Income and job level: JobLevel and MonthlyIncome have a strong positive correlation of 0.9503. Employees at higher job levels generally earn higher monthly incomes.

2. Department-wise Employee Attrition

The Sales department has the highest employee attrition rate at 20.63%, followed by Human Resources at 19.05% and Research & Development at 13.84%.
- Sales: 92 out of 446 employees left.
- Human Resources: 12 out of 63 employees left.
- Research & Development: 133 out of 961 employees left.

3.Overtime and Employee Attrition

Employees working overtime have a significantly higher attrition rate compared to employees who do not work overtime.
- Overtime – Yes: 30.53%
- Overtime – No: 10.44%
Finding: Employees working overtime have approximately 2.92 times the attrition rate of employees who do not work overtime. This suggests a strong association between overtime and employee turnover.
## 4. Recommendations

1. Improve employee retention: Monitor attrition rates across departments, job roles, overtime status and job satisfaction levels. Investigate groups with higher attrition rates and develop suitable retention strategies.

2. Support employee development: Provide career development opportunities, training programmes and fair performance-based salary reviews to support employee growth and satisfaction.

## 5. Limitations

- The analysis uses a single HR dataset and may not represent every organization.
- The dataset does not provide a time-based history for analysing actual attrition trends over time.
- Correlation shows relationships between variables but does not prove cause and effect.
- The department budget table uses sample values created for the merge exercise, not actual company financial information.

## 6. Conclusion

This project demonstrates how Python and data analysis techniques can be used to clean, explore, analyse and visualize employee data. The findings highlight relationships between job level, income, work experience and performance. The analysis can help organizations investigate employee attrition and make more informed workforce decisions.