
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import date

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="IT Audit & Risk Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# PROFESSIONAL CHARCOAL & ELECTRIC PURPLE THEME
# =========================================================
st.markdown("""
<style>
    .stApp {
        background-color: #15131D;
        color: #EAE6F5;
    }
    /* Reduce space above dashboard heading */
section.main > div.block-container {
    padding-top: 1rem !important;
}

    section[data-testid="stSidebar"] {
        background-color: #201C2D;
    }

    h1, h2, h3 {
        color: #EAE6F5 !important;
    }

    p, label, span {
        color: #D7D0E8;
    }

    div[data-testid="stMetric"] {
    background-color: #29243A;
    border: 1.5px solid #9166F2;
    padding: 10px 6px;
    border-radius: 12px;
    min-width: 0;
}

div[data-testid="stMetricLabel"] {
    color: #B9A8E8;
    font-size: 0.75rem !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
}

div[data-testid="stMetricLabel"] p {
    font-size: 0.75rem !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF;
    font-size: 1.25rem !important;
    white-space: nowrap !important;
}

    .insight-card {
        background-color: #29243A;
        border-left: 4px solid #9166F2;
        padding: 16px;
        border-radius: 8px;
        margin-bottom: 10px;
    }

    .stDownloadButton button {
        background-color: #9166F2;
        color: white;
        border-radius: 8px;
        border: none;
    }
        /* Risk Methodology Expander */
    div[data-testid="stExpander"] {
        background-color: #29243A !important;
        border: 1px solid #493B68;
        border-radius: 12px;
    }

    div[data-testid="stExpander"] details summary {
        background-color: #29243A !important;
        color: #EAE6F5 !important;
        border-radius: 12px;
    }

    div[data-testid="stExpander"] details summary p,
    div[data-testid="stExpander"] details summary span {
        color: #EAE6F5 !important;
    }

    div[data-testid="stExpander"] div[data-testid="stExpanderDetails"] {
        background-color: #29243A !important;
        color: #EAE6F5 !important;
    }
        /* Improve Plotly chart text visibility */
    .stPlotlyChart .js-plotly-plot .plotly text {
        fill: #FFFFFF !important;
    }

    .stPlotlyChart .js-plotly-plot .plotly .gtitle {
        fill: #FFFFFF !important;
    }

    /* Improve chart backgrounds */
    .stPlotlyChart {
        background-color: #15131D;
    }
        /* Premium CSV Upload Frame */
    div[data-testid="stFileUploader"] {
        background-color: #29243A !important;
        border: 2px solid #9166F2 !important;
        border-radius: 16px !important;
        padding: 18px !important;
        box-shadow: 0 0 16px rgba(145, 102, 242, 0.25);
        margin-top: 10px;
        margin-bottom: 15px;
    }

    /* Inner upload area */
    div[data-testid="stFileUploader"] section {
        background-color: #201C2D !important;
        border: 1px dashed #9166F2 !important;
        border-radius: 12px !important;
    }

    /* Upload instructions and text */
    div[data-testid="stFileUploader"] label,
    div[data-testid="stFileUploader"] span,
    div[data-testid="stFileUploader"] small {
        color: #EAE6F5 !important;
    }

    /* Browse files button */
    div[data-testid="stFileUploader"] button {
        background-color: #9166F2 !important;
        color: #FFFFFF !important;
        border: none !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
    }

    div[data-testid="stFileUploader"] button:hover {
        background-color: #7650D5 !important;
    }
    /* Audit Findings Register - Search Box */
div[data-testid="stTextInput"] input {
    background-color: #29243A !important;
    color: #EAE6F5 !important;
    border: 1px solid #9166F2 !important;
    border-radius: 8px !important;
    font-size: 14px !important;
}

/* Search placeholder */
div[data-testid="stTextInput"] input::placeholder {
    color: #B9AECF !important;
    opacity: 1 !important;
}

/* Search label */
div[data-testid="stTextInput"] label {
    color: #EAE6F5 !important;
}
                /* Dashboard Multiselect Controls */

    div[data-baseweb="select"] > div {
        background-color: #29243A !important;
        border: 1px solid #9166F2 !important;
        border-radius: 10px !important;
    }

    /* Selected filter tags */
    span[data-baseweb="tag"] {
        background-color: #493B68 !important;
        border: 1px solid #9166F2 !important;
        border-radius: 7px !important;
    }

    span[data-baseweb="tag"] span {
        color: #EAE6F5 !important;
    }

    /* Filter input */
    div[data-baseweb="select"] input {
        color: #EAE6F5 !important;
        -webkit-text-fill-color: #EAE6F5 !important;
    }

    /* Dropdown options */
    div[data-baseweb="popover"] ul,
    div[data-baseweb="popover"] li {
        background-color: #29243A !important;
        color: #EAE6F5 !important;
    }

    div[data-baseweb="popover"] li:hover {
        background-color: #493B68 !important;
    }
/* Findings Register column headings */
div[data-testid="stDataFrame"] [role="columnheader"] {
    background-color: #29243A !important;
    color: #FFFFFF !important;
    font-weight: 900 !important;
    border-bottom: 2px solid #9166F2 !important;
}    
</style>
""", unsafe_allow_html=True)

# =========================================================
# SAMPLE AUDIT DATA
# Illustrative data for portfolio demonstration only
# =========================================================
audit_data = [
    ["AUD-001", "Finance", "Access Management", "Excessive user access", "Critical", "Open", "High", 5, 5, "2026-01-12", "2026-03-15"],
    ["AUD-002", "IT", "Cybersecurity", "Critical patches not applied", "Critical", "In Progress", "High", 5, 5, "2026-01-20", "2026-03-20"],
    ["AUD-003", "Operations", "Business Continuity", "Backup recovery test failure", "High", "Open", "High", 4, 5, "2026-02-05", "2026-04-10"],
    ["AUD-004", "HR", "Data Protection", "Employee records not restricted", "High", "Closed", "Medium", 4, 4, "2026-02-14", "2026-04-15"],
    ["AUD-005", "Finance", "Financial Controls", "Incomplete approval evidence", "Medium", "Closed", "Medium", 3, 3, "2026-03-03", "2026-05-10"],
    ["AUD-006", "IT", "Identity Management", "Privileged accounts not reviewed", "High", "In Progress", "High", 4, 5, "2026-03-18", "2026-05-20"],
    ["AUD-007", "Procurement", "Vendor Risk", "Vendor due diligence incomplete", "High", "Open", "High", 4, 4, "2026-03-25", "2026-05-25"],
    ["AUD-008", "Operations", "Change Management", "Emergency changes not documented", "Medium", "In Progress", "Medium", 3, 4, "2026-04-06", "2026-06-10"],
    ["AUD-009", "IT", "Network Security", "Firewall rules not reviewed", "High", "Open", "High", 4, 5, "2026-04-16", "2026-06-20"],
    ["AUD-010", "Finance", "Fraud Prevention", "Segregation of duties conflict", "Critical", "In Progress", "High", 5, 5, "2026-05-02", "2026-07-05"],
    ["AUD-011", "HR", "Access Management", "Leaver access not removed promptly", "High", "Closed", "Medium", 4, 4, "2026-05-14", "2026-07-15"],
    ["AUD-012", "Operations", "IT Operations", "System monitoring gaps", "Medium", "Open", "Medium", 3, 3, "2026-05-22", "2026-07-25"],
    ["AUD-013", "IT", "Cybersecurity", "Security awareness coverage low", "Medium", "Closed", "Low", 3, 3, "2026-06-04", "2026-08-10"],
    ["AUD-014", "Procurement", "Vendor Risk", "Expired supplier security review", "High", "In Progress", "High", 4, 4, "2026-06-17", "2026-08-20"],
    ["AUD-015", "Finance", "Data Governance", "Sensitive reports shared broadly", "High", "Open", "High", 4, 5, "2026-07-01", "2026-09-05"],
    ["AUD-016", "IT", "Disaster Recovery", "Recovery objectives not validated", "Critical", "Open", "High", 5, 5, "2026-07-13", "2026-09-15"],
    ["AUD-017", "Operations", "Change Management", "Change approvals not retained", "Medium", "Closed", "Medium", 3, 3, "2026-08-02", "2026-10-05"],
    ["AUD-018", "HR", "Data Protection", "Retention schedule not enforced", "Medium", "In Progress", "Medium", 3, 4, "2026-08-18", "2026-10-20"],
    ["AUD-019", "Finance", "Financial Controls", "Reconciliation review delayed", "High", "Open", "High", 4, 4, "2026-09-03", "2026-11-01"],
    ["AUD-020", "IT", "Identity Management", "Multi-factor authentication gaps", "Critical", "In Progress", "High", 5, 5, "2026-09-16", "2026-11-10"],
    ["AUD-021", "Procurement", "Vendor Risk", "Contract security clauses missing", "Medium", "Closed", "Medium", 3, 3, "2026-10-01", "2026-12-05"],
    ["AUD-022", "Operations", "Business Continuity", "Business continuity plan outdated", "High", "Open", "High", 4, 4, "2026-10-12", "2026-12-15"],
    ["AUD-023", "HR", "Access Management", "Role permissions not recertified", "High", "Open", "High", 4, 4, "2026-10-20", "2026-12-20"],
    ["AUD-024", "IT", "IT Operations", "Asset inventory incomplete", "Low", "Closed", "Low", 2, 2, "2026-10-28", "2026-12-30"],
]

columns = [
    "Finding ID", "Department", "Audit Area", "Finding",
    "Risk Level", "Status", "Control Rating",
    "Likelihood", "Impact", "Identified Date", "Due Date"
]

df = pd.DataFrame(audit_data, columns=columns)
# Download a sample audit findings CSV template
sample_csv = df.to_csv(index=False).encode("utf-8")

st.sidebar.download_button(
    label="Download Sample CSV Template",
    data=sample_csv,
    file_name="audit_findings_template.csv",
    mime="text/csv"
)
uploaded_file = st.sidebar.file_uploader(
    "Upload Audit Findings (CSV)",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        uploaded_df = pd.read_csv(uploaded_file)

        required_columns = [
            "Finding ID",
            "Department",
            "Audit Area",
            "Finding",
            "Risk Level",
            "Status",
            "Control Rating",
            "Likelihood",
            "Impact",
            "Identified Date",
            "Due Date"
        ]

        missing_columns = [
            col for col in required_columns
            if col not in uploaded_df.columns
        ]

        if missing_columns:
            st.sidebar.error(
                f"Missing required columns: {', '.join(missing_columns)}"
            )
            st.stop()

        df = uploaded_df.copy()
        st.sidebar.markdown(
    """
    <div style="
        background-color: #29243A;
        border: 1px solid #55C7A5;
        border-left: 4px solid #55C7A5;
        border-radius: 10px;
        padding: 14px;
        color: #EAE6F5;
        font-weight: 600;
        margin-top: 12px;
    ">
        ✓ CSV uploaded successfully!
    </div>
    """,
    unsafe_allow_html=True
)


    except Exception as e:
        st.sidebar.error(f"Unable to read CSV: {e}")
        st.stop()
        # Validate empty required fields
required_fields = [
    "Finding ID",
    "Department",
    "Audit Area",
    "Finding",
    "Risk Level",
    "Status",
    "Control Rating"
]

empty_fields = [
    col for col in required_fields
    if df[col].isna().any() or df[col].astype(str).str.strip().eq("").any()
]

if empty_fields:
    st.error(
        f"Missing values detected in required fields: {', '.join(empty_fields)}. "
        "Please complete all required fields in your CSV."
    )
    st.stop()
# Validate duplicate Finding IDs
duplicate_ids = df.loc[
    df["Finding ID"].astype("string").str.strip().duplicated(keep=False),
    "Finding ID"
].dropna().unique().tolist()

if duplicate_ids:
    st.error(
        f"Duplicate Finding IDs detected: {', '.join(duplicate_ids)}. "
        "Each Finding ID must be unique."
    )
    st.stop()
# Validate date fields
df["Identified Date"] = pd.to_datetime(df["Identified Date"], errors="coerce")
df["Due Date"] = pd.to_datetime(df["Due Date"], errors="coerce")

if df[["Identified Date", "Due Date"]].isna().any().any():
    st.error("The CSV contains missing or invalid dates in Identified Date or Due Date.")
    st.stop()
# Validate Likelihood and Impact values
df["Likelihood"] = pd.to_numeric(df["Likelihood"], errors="coerce")
df["Impact"] = pd.to_numeric(df["Impact"], errors="coerce")

invalid_scores = df["Likelihood"].isna() | df["Impact"].isna()

if invalid_scores.any():
    st.error("Likelihood and Impact must contain valid numbers.")
    st.stop()

if not df["Likelihood"].between(1, 5).all() or not df["Impact"].between(1, 5).all():
    st.error("Likelihood and Impact values must be between 1 and 5.")
    st.stop()
# Risk score = likelihood x impact
df["Risk Score"] = df["Likelihood"] * df["Impact"]

# Risk rating based on score
def calculate_risk(score):
    if score >= 20:
        return "Critical"
    elif score >= 12:
        return "High"
    elif score >= 6:
        return "Medium"
    return "Low"

df["Calculated Risk"] = df["Risk Score"].apply(calculate_risk)

# Overdue status
today = pd.Timestamp(date.today())

df["Overdue"] = (
    (df["Status"] != "Closed") &
    (df["Due Date"] < today)
)

df["Days Open"] = (
    today - df["Identified Date"]
).dt.days.clip(lower=0)

# =========================================================
# DASHBOARD HEADER
# =========================================================
st.title("IT Audit & Risk Analytics")
st.markdown(
    "Executive dashboard for audit findings, risk exposure, "
    "control weaknesses and remediation performance."
)


st.divider()

# =========================================================
# SIDEBAR FILTERS
# =========================================================
st.sidebar.title("Dashboard Filters")

departments = sorted(df["Department"].unique())
risk_levels = ["Critical", "High", "Medium", "Low"]
statuses = ["Open", "In Progress", "Closed"]

selected_departments = st.sidebar.multiselect(
    "Department",
    departments,
    default=departments
)

selected_risks = st.sidebar.multiselect(
    "Risk Level",
    risk_levels,
    default=risk_levels
)

selected_statuses = st.sidebar.multiselect(
    "Finding Status",
    statuses,
    default=statuses
)

filtered_df = df[
    df["Department"].isin(selected_departments) &
    df["Risk Level"].isin(selected_risks) &
    df["Status"].isin(selected_statuses)
].copy()

st.sidebar.divider()
st.sidebar.caption("Use the filters to explore audit findings.")

# =========================================================
# EXECUTIVE KPI METRICS
# =========================================================
total_findings = len(filtered_df)

open_count = len(
    filtered_df[filtered_df["Status"] == "Open"]
)

critical_count = len(
    filtered_df[filtered_df["Risk Level"] == "Critical"]
)

overdue_count = int(filtered_df["Overdue"].sum())

closed_count = len(
    filtered_df[filtered_df["Status"] == "Closed"]
)

remediation_rate = (
    closed_count / total_findings * 100
    if total_findings else 0
)

k1, k2, k3, k4, k5 = st.columns(5, gap="small")

with k1:
    with st.container(border=True):
        st.metric("Total Findings", total_findings)

with k2:
    with st.container(border=True):
        st.metric("Open Findings", open_count)

with k3:
    with st.container(border=True):
        st.metric("Critical Risks", critical_count)

with k4:
    with st.container(border=True):
        st.metric("Overdue Actions", overdue_count)

with k5:
    with st.container(border=True):
        st.metric("Remediation Rate", f"{remediation_rate:.1f}%")

st.divider()

# =========================================================
# EXECUTIVE INSIGHTS
# =========================================================
st.subheader("Executive Risk Summary")

if filtered_df.empty:
    st.info("No findings match the selected filters.")
else:
    high_critical = filtered_df[
        filtered_df["Risk Level"].isin(["Critical", "High"])
    ]

    top_department = (
        filtered_df.groupby("Department")["Risk Score"]
        .sum()
        .sort_values(ascending=False)
    )

    top_area = (
        filtered_df.groupby("Audit Area")["Risk Score"]
        .sum()
        .sort_values(ascending=False)
    )

    i1, i2, i3 = st.columns(3)

    with i1:
        st.markdown(
            f"""
            <div class="insight-card">
            <b>Priority Risk Areas</b><br>
            {len(high_critical)} high or critical findings require
            management attention.
            </div>
            """,
            unsafe_allow_html=True
        )

    with i2:
        if not top_department.empty:
            st.markdown(
                f"""
                <div class="insight-card">
                <b>Highest Risk Department</b><br>
                {top_department.index[0]} has the highest
                cumulative risk score.
                </div>
                """,
                unsafe_allow_html=True
            )

    with i3:
        if not top_area.empty:
            st.markdown(
                f"""
                <div class="insight-card">
                <b>Key Audit Area</b><br>
                {top_area.index[0]} has the highest
                cumulative risk score.
                </div>
                """,
                unsafe_allow_html=True
            )

with st.expander("📘 Risk Scoring Methodology"):
    st.markdown("""
    **Risk Score = Likelihood × Impact**

    Each factor is rated from 1 to 5.

    - **Critical:** 20–25
    - **High:** 12–19
    - **Medium:** 6–11
    - **Low:** 1–5

    Risk ratings are illustrative and based on a simulated audit dataset.
    """)

    st.markdown("### Try the Risk Score Calculator")

    likelihood = st.select_slider(
        "Likelihood",
        options=[1, 2, 3, 4, 5],
        value=3
    )

    impact = st.select_slider(
        "Impact",
        options=[1, 2, 3, 4, 5],
        value=3
    )

    calculated_score = likelihood * impact

    if calculated_score >= 20:
        calculated_level = "Critical"
    elif calculated_score >= 12:
        calculated_level = "High"
    elif calculated_score >= 6:
        calculated_level = "Medium"
    else:
        calculated_level = "Low"

    st.metric("Calculated Risk Score", calculated_score)

    st.markdown(
        f"**Risk Level:** {calculated_level}"
    )
   
# =========================================================
# UPLOADED AUDIT DATA PREVIEW
# =========================================================
if uploaded_file is not None:
    with st.expander("📋 Uploaded Audit Findings — Data Preview", expanded=False):
        st.dataframe(
            df.head(10),
            width="stretch",
            hide_index=True
        )


# ANALYTICS TABS
# =========================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "Risk Analysis",
    "Remediation",
    "Department Analysis",
    "Findings Register"
])

# =========================================================
# TAB 1: RISK ANALYSIS
# =========================================================
with tab1:
    st.subheader("Risk Distribution")

    c1, c2 = st.columns(2)

    with c1:
        risk_counts = (
            filtered_df["Risk Level"]
            .value_counts()
            .reindex(risk_levels, fill_value=0)
            .reset_index()
        )

        risk_counts.columns = ["Risk Level", "Findings"]

        risk_chart = px.bar(
            risk_counts,
            x="Risk Level",
            y="Findings",
            color="Risk Level",
            category_orders={"Risk Level": risk_levels},
            color_discrete_map={
                "Critical": "#F05D6C",
                "High": "#F29E4C",
                "Medium": "#9166F2",
                "Low": "#55C7A5"
            },
            title="Findings by Risk Level"
        )
        risk_chart.update_traces(
            hovertemplate=(
                "<b>Risk Level: %{x}</b><br>"
                "Number of Findings: %{y}<br>"
                "<extra></extra>"
            )
        )    
        
        risk_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            showlegend=False,
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(color="#EAE6F5", size=13)
            )
        )


        st.plotly_chart(risk_chart, width="stretch")

    with c2:
        status_counts = (
            filtered_df["Status"]
            .value_counts()
            .reset_index()
        )

        status_counts.columns = ["Status", "Findings"]

        status_chart = px.pie(
            status_counts,
            names="Status",
            values="Findings",
            hole=0.55,
            color="Status",
            color_discrete_map={
                "Open": "#F05D6C",
                "In Progress": "#9166F2",
                "Closed": "#55C7A5"
            },
            title="Finding Status"
        )

        
        status_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(color="#EAE6F5", size=13)
            )
        )


        st.plotly_chart(status_chart, width="stretch")
    st.subheader("Interactive 3D Risk Exposure")

    if not filtered_df.empty:
        risk_3d = px.scatter_3d(
            filtered_df,
            x="Likelihood",
            y="Impact",
            z="Risk Score",
            color="Risk Level",
            color_discrete_map={
                "Critical": "#F05D6C",
                "High": "#F29E4C",
                "Medium": "#9166F2",
                "Low": "#55C7A5"
            },
            custom_data=[
                "Finding ID",
                "Department",
                "Audit Area",
                "Status"
            ],
           
        )

        risk_3d.update_traces(
            hovertemplate=(
                "<b>Finding ID: %{customdata[0]}</b><br>"
                "Department: %{customdata[1]}<br>"
                "Audit Area: %{customdata[2]}<br>"
                "Status: %{customdata[3]}<br>"
                "Likelihood: %{x}<br>"
                "Impact: %{y}<br>"
                "Risk Score: %{z}<br>"
                "<extra></extra>"
            )
        )
        risk_3d.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            font=dict(color="#FFFFFF"),
            scene=dict(
                bgcolor="#15131D",
                xaxis_title="Likelihood",
                yaxis_title="Impact",
                zaxis_title="Risk Score"
            ),
            height=650,
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(
                    color="#EAE6F5",
                    size=13
                )
            )
        )

        st.plotly_chart(risk_3d, width="stretch")
    st.subheader("Risk Heatmap: Likelihood vs Impact")

    if not filtered_df.empty:
        heatmap_data = filtered_df.pivot_table(
            index="Impact",
            columns="Likelihood",
            values="Finding ID",
            aggfunc="count",
            fill_value=0
        )

        heatmap = px.imshow(
            heatmap_data,
            labels={
                "x": "Likelihood",
                "y": "Impact",
                "color": "Findings"
            },
            color_continuous_scale=[
                "#29243A", "#6845B8", "#9166F2", "#F05D6C"
            ],
            title="Risk Concentration Matrix",
            aspect="auto"
        )

        
        heatmap.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(color="#EAE6F5", size=13)
            )
        )


        st.plotly_chart(heatmap, width="stretch")

# =========================================================
# TAB 2: REMEDIATION
# =========================================================
with tab2:
    st.subheader("Remediation Performance")

    c1, c2 = st.columns(2)

    with c1:
        remediation = (
            filtered_df.groupby("Status")
            .size()
            .reset_index(name="Findings")
        )

        remediation_chart = px.bar(
            remediation,
            x="Status",
            y="Findings",
            color="Status",
            color_discrete_map={
                "Open": "#F05D6C",
                "In Progress": "#9166F2",
                "Closed": "#55C7A5"
            },
            title="Remediation Status"
        )

        
        remediation_chart.update_traces(
            hovertemplate=(
                "<b>Status: %{x}</b><br>"
                "Number of Findings: %{y}<br>"
                "<extra></extra>"
            )
        )

        remediation_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            showlegend=False,
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(color="#EAE6F5", size=13)
            )
        )

        st.plotly_chart(remediation_chart, width="stretch")

    with c2:
        overdue_data = filtered_df[
            filtered_df["Status"] != "Closed"
        ].copy()

        overdue_data["Due Status"] = overdue_data["Overdue"].map({
            True: "Overdue",
            False: "Within Due Date"
        })

        overdue_chart = px.pie(
            overdue_data,
            names="Due Status",
            hole=0.55,
            color="Due Status",
            color_discrete_map={
                "Overdue": "#F05D6C",
                "Within Due Date": "#55C7A5"
            },
            title="Open Findings: Due Date Status"
        )

        
        overdue_chart.update_traces(
            hovertemplate=(
                "<b>%{label}</b><br>"
                "Number of Findings: %{value}<br>"
                "Percentage: %{percent}<br>"
                "<extra></extra>"
            )
        )

        overdue_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(color="#EAE6F5", size=13)
            )
        )

        st.plotly_chart(overdue_chart, width="stretch")

    st.subheader("Findings Over Time")

    trend_data = (
        filtered_df.groupby(
            filtered_df["Identified Date"].dt.to_period("M")
        )
        .size()
        .reset_index(name="Findings")
    )

    if not trend_data.empty:
        trend_data["Month"] = (
            trend_data["Identified Date"].astype(str)
        )

        trend_chart = px.line(
            trend_data,
            x="Month",
            y="Findings",
            markers=True,
            title="Monthly Findings Identified"
        )

        trend_chart.update_traces(
            line_color="#9166F2",
            marker_color="#EAE6F5"
        )

        trend_chart.update_layout(
    template="plotly_dark",
    paper_bgcolor="#15131D",
    plot_bgcolor="#15131D",
    hovermode="closest",
    hoverlabel=dict(
        bgcolor="#29243A",
        bordercolor="#9166F2",
        font=dict(
            color="#EAE6F5",
            size=13
        )
    )
)

        st.plotly_chart(trend_chart, width="stretch")

# =========================================================
# TAB 3: DEPARTMENT ANALYSIS
# =========================================================
with tab3:
    st.subheader("Departmental Risk Comparison")

    department_summary = (
        filtered_df.groupby("Department")
        .agg(
            Findings=("Finding ID", "count"),
            Total_Risk_Score=("Risk Score", "sum"),
            Critical_Findings=(
                "Risk Level",
                lambda x: (x == "Critical").sum()
            )
        )
        .reset_index()
    )

    if not department_summary.empty:
        department_chart = px.bar(
            department_summary,
            x="Department",
            y="Total_Risk_Score",
            color="Total_Risk_Score",
            color_continuous_scale=["#493B68", "#9166F2", "#F05D6C"],
            title="Cumulative Risk Score by Department"
        )

        
        department_chart.update_traces(
            hovertemplate=(
                "<b>Department: %{x}</b><br>"
                "Cumulative Risk Score: %{y}<br>"
                "<extra></extra>"
            )
        )

        department_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            coloraxis_showscale=False,
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(color="#EAE6F5", size=13)
            )
        )

        st.plotly_chart(department_chart, width="stretch")

        st.dataframe(
            department_summary,
            width="stretch",
            hide_index=True
        )

    st.subheader("Audit Area Risk Exposure")

    area_summary = (
        filtered_df.groupby("Audit Area")
        .agg(
            Findings=("Finding ID", "count"),
            Total_Risk_Score=("Risk Score", "sum")
        )
        .reset_index()
        .sort_values("Total_Risk_Score", ascending=False)
    )

    if not area_summary.empty:
        area_chart = px.bar(
            area_summary,
            x="Total_Risk_Score",
            y="Audit Area",
            orientation="h",
            color="Total_Risk_Score",
            color_continuous_scale=["#493B68", "#9166F2"],
            title="Risk Score by Audit Area"
        )

        
        area_chart.update_traces(
            hovertemplate=(
                "<b>Audit Area: %{y}</b><br>"
                "Cumulative Risk Score: %{x}<br>"
                "<extra></extra>"
            )
        )

        area_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="#15131D",
            plot_bgcolor="#15131D",
            coloraxis_showscale=False,
            hovermode="closest",
            hoverlabel=dict(
                bgcolor="#29243A",
                bordercolor="#9166F2",
                font=dict(color="#EAE6F5", size=13)
            )
        )

        st.plotly_chart(area_chart, width="stretch")

# =========================================================
# TAB 4: FINDINGS REGISTER
# =========================================================
with tab4:
    st.subheader("Audit Findings Register")

    search_text = st.text_input(
        "Search findings",
        placeholder="Search finding, department, audit area or ID..."
    )

    register_df = filtered_df.copy()

    if search_text:
        search_columns = [
            "Finding ID", "Department", "Audit Area", "Finding"
        ]

        mask = register_df[search_columns].astype(str).apply(
            lambda column: column.str.contains(
                search_text, case=False, na=False
            )
        ).any(axis=1)

        register_df = register_df[mask]

    display_columns = [
        "Finding ID", "Department", "Audit Area", "Finding",
        "Risk Level", "Risk Score", "Status",
        "Control Rating", "Due Date", "Overdue"
    ]

    # Format dates for display
findings_display = register_df[display_columns].copy()

findings_display["Due Date"] = pd.to_datetime(
    findings_display["Due Date"], errors="coerce"
).dt.strftime("%d %b %Y").fillna("")

# Convert findings register to HTML
findings_html = findings_display.to_html(
    index=False,
    escape=True,
    border=0,
    classes="findings-table"
)

# Display custom scrollable findings register
st.markdown(
    """
    <style>
    .findings-table-container {
        max-height: 520px;
        overflow-y: auto;
        overflow-x: auto;
        border: 1px solid #9166F2;
        border-radius: 10px;
    }

    .findings-table {
        width: 100%;
        border-collapse: collapse;
        background-color: #29243A;
        color: #EAE6F5;
        font-size: 14px;
    }

    .findings-table th {
        position: sticky;
        top: 0;
        background-color: #15131D;
        color: #FFFFFF;
        font-weight: 900;
        padding: 14px;
        text-align: left;
        border-bottom: 2px solid #9166F2;
        white-space: nowrap;
    }

    .findings-table td {
        background-color: #29243A;
        color: #EAE6F5;
        padding: 12px;
        border-bottom: 1px solid #493B68;
        white-space: nowrap;
    }

    .findings-table tr:hover td {
        background-color: #493B68;
    }
    /* KPI card text adjustments */
div[data-testid="stMetricLabel"] p {
    font-size: 0.75rem !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
}

div[data-testid="stMetricValue"] {
    font-size: 1.25rem !important;
    white-space: nowrap !important;
    overflow: visible !important;
}
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="findings-table-container">{findings_html}</div>',
    unsafe_allow_html=True
) 


csv_data = register_df[display_columns].to_csv(index=False)

st.download_button(
        label="Download Findings Register (CSV)",
        data=csv_data,
        file_name="it_audit_findings_register.csv",
        mime="text/csv"
    )

# =========================================================
# FOOTER
# =========================================================
st.divider()

st.caption(
    "IT Audit & Risk Analytics Dashboard | "
    "Python • Pandas • Plotly • Streamlit | "
    "Project by Jane Nkem Agu"
)
