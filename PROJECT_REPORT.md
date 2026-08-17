# Data Breach Analysis by Industry

## 1. Abstract

Data breaches are a major cybersecurity problem because they can expose personal, financial, healthcare, educational, and organizational information. This project develops an interactive data analytics dashboard for studying breach patterns by year, industry, breach source, and number of records or individuals affected. The system uses Python, Pandas, Streamlit, and Plotly to transform breach records into interactive visualizations and summary statistics. Privacy Rights Clearinghouse is proposed as the primary breach-data source, while IBM Cost of a Data Breach reports are used for contextual industry-cost analysis. The project helps identify industries with high breach frequency, industries experiencing high-impact incidents, and common breach methods.

## 2. Problem Statement

Organizations generate and store large quantities of sensitive information. When security controls fail, attackers or accidental events can expose this information. Large breach datasets are difficult to interpret using raw tables alone. A dashboard is therefore required to organize breach information and present meaningful patterns for cybersecurity analysis.

## 3. Objectives

- Analyze breach notifications across multiple years.
- Calculate breach count by year.
- Compare breach frequency across industries.
- Calculate total records/individuals affected by industry.
- Identify common breach sources or methods.
- Identify the largest individual breach notifications.
- Provide interactive filtering and data export.
- Support cybersecurity risk discussions using data-driven evidence.

## 4. Methodology

The project follows these stages:

1. Data collection from an authorized breach dataset.
2. Data cleaning and standardization.
3. Conversion of year and affected-record fields into numeric values.
4. Handling of missing or unknown categories.
5. Grouping records by year, industry, and breach source.
6. Calculation of breach counts and affected-record totals.
7. Interactive visualization using Plotly.
8. Dashboard development using Streamlit.
9. Interpretation of results for cybersecurity risk analysis.

## 5. System Modules

### Data Import Module
Reads CSV breach records supplied by the user.

### Data Cleaning Module
Standardizes column names, converts numeric fields, and handles missing values.

### Analysis Module
Computes:
- breach count by year,
- breach count by industry,
- total affected records,
- average affected records,
- source/method distribution,
- largest breach notifications.

### Visualization Module
Creates interactive line charts, bar charts, pie charts, and tables.

### Dashboard Module
Provides filters for year, industry, and breach source/method and allows filtered data export.

## 6. Technology Requirements

### Software
- Python 3.10 or later
- Pandas
- NumPy
- Plotly
- Streamlit
- VS Code or another Python IDE
- Web browser

### Hardware
- Processor: Intel Core i5 / AMD Ryzen 5 or above
- RAM: 8 GB recommended
- Storage: 2 GB or more available for the project and dataset
- Operating System: Windows, Linux, or macOS

## 7. Expected Results

The dashboard is expected to show:
- how breach frequency changes over time,
- which industries have the most breach notifications,
- which industries have the highest number of affected records,
- which breach sources/methods occur most frequently,
- which individual incidents have the largest reported impact.

A key analytical distinction is that breach frequency and breach impact are different measures. An industry can have many smaller incidents while another industry may have fewer incidents but a much larger number of affected records.

## 8. Limitations

Privacy Rights Clearinghouse explains that its chronology is based on publicly reported breach notifications and should not be considered a complete record of every U.S. data breach. Reporting thresholds and disclosure practices vary. Also, affected-person totals are not necessarily unique people across all incidents.

## 9. Conclusion

The proposed Data Breach Analysis by Industry system converts large breach datasets into an accessible cybersecurity analytics dashboard. By combining temporal, industry, source, and impact analysis, the system helps users understand where breach activity is concentrated and which incidents create the largest reported exposure. The project demonstrates practical skills in data preprocessing, exploratory data analysis, visualization, dashboard development, and cybersecurity data interpretation.

## 10. References

Privacy Rights Clearinghouse — Data Breach Chronology:
https://privacyrights.org/data-breaches

IBM — Cost of a Data Breach Report:
https://www.ibm.com/reports/data-breach
