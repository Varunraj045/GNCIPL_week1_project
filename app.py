
import io
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Data Breach Analysis by Industry",
    page_icon="🔐",
    layout="wide"
)

st.title("🔐 Data Breach Analysis by Industry")
st.caption("Cybersecurity internship project — breach trends, affected records, and industry risk")

DATA_PATH = Path(__file__).parent / "data" / "sample_breach_data.csv"

@st.cache_data
def load_csv(uploaded_file=None):
    if uploaded_file is not None:
        return pd.read_csv(uploaded_file)
    return pd.read_csv(DATA_PATH)

def normalize_columns(df):
    df = df.copy()
    df.columns = [
        str(c).strip().lower().replace(" ", "_").replace("-", "_")
        for c in df.columns
    ]

    aliases = {
        "records_affected": [
            "records_affected", "individuals_affected", "affected",
            "affected_individuals", "total_affected", "number_affected"
        ],
        "year": ["year", "breach_year", "date_year"],
        "industry": ["industry", "sector", "organization_type", "org_type"],
        "source": ["source", "breach_source", "breach_type", "method", "breach_method"],
        "organization": ["organization", "organization_name", "company", "name"],
    }

    for target, candidates in aliases.items():
        if target not in df.columns:
            for candidate in candidates:
                if candidate in df.columns:
                    df[target] = df[candidate]
                    break

    required = ["year", "industry", "records_affected"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing) +
            ". Required: year, industry, records_affected."
        )

    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["records_affected"] = pd.to_numeric(df["records_affected"], errors="coerce").fillna(0)
    df["industry"] = df["industry"].fillna("Unknown").astype(str).str.strip()
    if "source" not in df.columns:
        df["source"] = "Unknown"
    df["source"] = df["source"].fillna("Unknown").astype(str).str.strip()

    return df.dropna(subset=["year"]).copy()

st.sidebar.header("Data")
uploaded = st.sidebar.file_uploader(
    "Upload PRC CSV / compatible breach CSV",
    type=["csv"],
    help="Upload the Privacy Rights Clearinghouse CSV sample or your internship dataset."
)

try:
    df = normalize_columns(load_csv(uploaded))
except Exception as e:
    st.error(str(e))
    st.stop()

if uploaded is None:
    st.info(
        "Demo mode: the included CSV is synthetic data for demonstrating the dashboard. "
        "Replace it with the official Privacy Rights Clearinghouse sample/full dataset for real analysis."
    )

min_year, max_year = int(df["year"].min()), int(df["year"].max())
year_range = st.sidebar.slider(
    "Year range", min_year, max_year, (min_year, max_year)
)

industries = sorted(df["industry"].unique())
selected_industries = st.sidebar.multiselect(
    "Industry",
    industries,
    default=industries
)

sources = sorted(df["source"].unique())
selected_sources = st.sidebar.multiselect(
    "Breach source / method",
    sources,
    default=sources
)

filtered = df[
    df["year"].between(year_range[0], year_range[1])
    & df["industry"].isin(selected_industries)
    & df["source"].isin(selected_sources)
].copy()

# KPIs
total_breaches = len(filtered)
total_records = int(filtered["records_affected"].sum())
avg_records = int(filtered["records_affected"].mean()) if total_breaches else 0
max_breach = int(filtered["records_affected"].max()) if total_breaches else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Breach Notifications", f"{total_breaches:,}")
c2.metric("Records / Individuals Affected", f"{total_records:,}")
c3.metric("Average Affected per Notification", f"{avg_records:,}")
c4.metric("Largest Single Notification", f"{max_breach:,}")

st.divider()

# Row 1
col1, col2 = st.columns(2)

with col1:
    yearly = (
        filtered.groupby("year", as_index=False)
        .agg(breach_count=("year", "size"),
             records_affected=("records_affected", "sum"))
    )
    fig = px.line(
        yearly, x="year", y="breach_count", markers=True,
        title="Breach Count by Year",
        labels={"year": "Year", "breach_count": "Breach Notifications"}
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    industry_summary = (
        filtered.groupby("industry", as_index=False)
        .agg(
            breach_count=("industry", "size"),
            records_affected=("records_affected", "sum"),
            average_records=("records_affected", "mean")
        )
        .sort_values("records_affected", ascending=False)
    )
    fig = px.bar(
        industry_summary, x="industry", y="records_affected",
        title="Records Affected by Industry",
        labels={"industry": "Industry", "records_affected": "Records Affected"},
        text_auto=".2s"
    )
    fig.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(fig, use_container_width=True)

# Row 2
col3, col4 = st.columns(2)

with col3:
    fig = px.bar(
        industry_summary.sort_values("breach_count", ascending=False),
        x="industry", y="breach_count",
        title="Breach Count by Industry",
        labels={"industry": "Industry", "breach_count": "Breach Count"},
        text_auto=True
    )
    fig.update_layout(xaxis_tickangle=-35)
    st.plotly_chart(fig, use_container_width=True)

with col4:
    source_summary = (
        filtered.groupby("source", as_index=False)
        .agg(
            breach_count=("source", "size"),
            records_affected=("records_affected", "sum")
        )
        .sort_values("breach_count", ascending=False)
    )
    fig = px.pie(
        source_summary, names="source", values="breach_count",
        title="Breach Notifications by Source / Method",
        hole=0.35
    )
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Industry Risk Summary")
display_summary = industry_summary.copy()
display_summary["average_records"] = display_summary["average_records"].round(0).astype(int)
display_summary["records_affected"] = display_summary["records_affected"].astype(int)
display_summary = display_summary.rename(columns={
    "industry": "Industry",
    "breach_count": "Breach Count",
    "records_affected": "Records Affected",
    "average_records": "Average Records / Breach"
})
st.dataframe(display_summary, use_container_width=True, hide_index=True)

st.subheader("Top Breach Notifications by Impact")
top_cols = [c for c in ["breach_id", "organization", "year", "industry", "source", "records_affected", "state"] if c in filtered.columns]
top = filtered.sort_values("records_affected", ascending=False).head(15)[top_cols].copy()
top = top.rename(columns={"records_affected": "Records Affected"})
st.dataframe(top, use_container_width=True, hide_index=True)

# Download filtered analysis
csv_bytes = filtered.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download Filtered Data",
    data=csv_bytes,
    file_name="filtered_breach_analysis.csv",
    mime="text/csv"
)

st.divider()
st.markdown("### Data Interpretation")
st.markdown(
    """
- **Breach count** measures the number of breach notifications in the selected data.
- **Records affected** measures the sum of affected individuals/records reported by those notifications.
- A high breach count does not automatically mean the highest impact; a smaller number of very large breaches can dominate the affected-record total.
- When using the Privacy Rights Clearinghouse data, remember that its records are publicly reported breach notifications and may not represent every breach.
"""
)

st.caption(
    "Project sources: Privacy Rights Clearinghouse Data Breach Chronology; IBM Cost of a Data Breach reports. "
    "Use the official source files and cite the exact dataset version used in your final report."
)
