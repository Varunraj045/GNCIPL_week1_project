# Data Breach Analysis by Industry

**Domain:** Cybersecurity  
**Project Type:** Internship Data Analytics / Cybersecurity  
**Technology:** Python, Pandas, Streamlit, Plotly

## Objective

Analyze large-scale data breach records to identify:
1. Breach count by year.
2. Breach count by industry.
3. Number of records/individuals affected by industry.
4. Common breach sources/methods.
5. Largest breach notifications.
6. Differences between frequency and impact of breaches.

## Data sources

Primary source:
Privacy Rights Clearinghouse (PRC) — Data Breach Chronology:
https://privacyrights.org/data-breaches

PRC currently provides a 1,000-record sample for evaluation and offers the full database separately. The full chronology is a U.S. public-notification dataset and should not be treated as a complete census of every breach.

Secondary contextual source:
IBM Cost of a Data Breach Report:
https://www.ibm.com/reports/data-breach

## Important dataset note

The included `data/sample_breach_data.csv` is **synthetic demo data** created only so the application runs immediately.

For your actual internship submission, replace it with the official PRC sample/full dataset supplied or permitted by your internship organization. Do not present the demo results as real-world findings.

The application automatically tries to recognize common column names such as:
- year
- industry / sector / organization_type
- records_affected / individuals_affected / total_affected
- source / breach_type / breach_method
- organization / organization_name

If your PRC CSV uses different names, edit the alias mapping near the top of `app.py`.

## Installation

Open Command Prompt/PowerShell in this folder:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

A browser window should open with the dashboard.

## Dashboard features

- Interactive year filter
- Industry filter
- Breach source/method filter
- KPI cards
- Breach count by year
- Breach count by industry
- Records affected by industry
- Source/method distribution
- Industry summary table
- Top 15 high-impact notifications
- Filtered CSV export

## Suggested final project structure

```text
data_breach_analysis_project/
│
├── app.py
├── requirements.txt
├── README.md
│
└── data/
    └── sample_breach_data.csv
```

## Suggested future enhancements

- Add geographic heatmaps using latitude/longitude.
- Add breach-type trend analysis.
- Add event-level de-duplication using PRC event/group identifiers.
- Add notification-delay analysis.
- Add IBM industry cost benchmarks as a separate contextual analysis.
- Add a risk score using breach frequency and affected-record scale.
