# Employee Data Analysis – Week 1 Project

## Project Overview
This project analyses employee data to understand salary patterns, workforce distribution, and employee attrition using Python.

## Dataset
- Dataset: IBM HR Analytics Employee Attrition
- Total records: 1,470
- Total columns: 35
- Cleaned dataset: `data/clean_data.csv`

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook
- Streamlit

## Project Structure
```text
Project_Week1_Employee_Customer_DataAnalysis/
│
├── data/
│   ├── WA_Fn-UseC_-HR-Employee-Attrition.csv
│   └── clean_data.csv
│
├── notebooks/
│   └── employee_analysis.ipynb
│
├── reports/
│   ├── figures/
│   ├── employee_analysis.html
│   └── Project_Summary.md
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd Project_Week1_Employee_Customer_DataAnalysis
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Open the Jupyter Notebook:

```bash
jupyter notebook
```

Open `notebooks/employee_analysis.ipynb` and run the cells.

To launch the Streamlit dashboard:

```bash
python -m streamlit run app.py
```

## Analysis and Deliverables
- Data cleaning and preprocessing
- Exploratory Data Analysis (EDA)
- Five visualisations
- Summary report
- HTML notebook export
- Streamlit dashboard (bonus)

## Conclusion
The project explores employee data, identifies useful patterns, and provides recommendations to support workforce analysis.