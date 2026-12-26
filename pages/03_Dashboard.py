
import json

import streamlit as st
import pandas as pd
import plotly.express as px

from database.operations import get_assessments
from src.model import calculate_recruitment_costs
from pathlib import Path
from src.pdf_report import generate_pdf_report


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Dashboard | Proven Impact",
    page_icon="📊",
    layout="wide"
)

st.title("Recruitment Economics Dashboard")

st.write(
    "Explore the conventional recruitment costs "
    "recorded in your organisational assessments."
)

st.divider()


# =====================================
# LOAD SAVED ASSESSMENTS
# =====================================

assessments = get_assessments()

if not assessments:
    st.info(
        "No saved assessments yet. "
        "Complete and save an assessment first."
    )
    st.stop()


# =====================================
# LOAD STORED RESULTS
# =====================================

records = []

for assessment in assessments:

    stored_results = assessment.get("results_json")

    if stored_results:

        results = json.loads(stored_results)

    else:

        # Legacy records without stored calculations
        results = calculate_recruitment_costs(assessment)

    records.append({
        **assessment,
        **results
    })


df = pd.DataFrame(records)


# =====================================
# KEY PERFORMANCE INDICATORS
# =====================================

total_hires = int(df["hires"].sum())

total_cost = df["total_cost"].sum()

average_cost_per_hire = (
    total_cost / total_hires
    if total_hires > 0 else 0
)

average_days = df["days_to_fill"].mean()


st.subheader("Organisation Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total hires",
    f"{total_hires:,}"
)

col2.metric(
    "Total recruitment cost",
    f"£{total_cost:,.2f}"
)

col3.metric(
    "Average cost per hire",
    f"£{average_cost_per_hire:,.2f}"
)

col4.metric(
    "Average days to fill",
    f"{average_days:.1f}"
)


st.divider()


# =====================================
# COST BREAKDOWN
# =====================================

st.subheader("Recruitment Cost Breakdown")

cost_breakdown = pd.DataFrame({
    "Cost category": [
        "Recruitment",
        "Interviews",
        "Vacancy",
        "Onboarding",
        "Early attrition"
    ],
    "Cost": [
        (
            df["external_recruiting_cost"]
            + df["internal_recruiting_cost"]
        ).sum(),

        (
            df["interview_cost_per_hire"]
            * df["hires"]
        ).sum(),

        (
            df["vacancy_cost_per_hire"]
            * df["hires"]
        ).sum(),

        (
            df["onboarding_cost_per_hire"]
            * df["hires"]
        ).sum(),

        (
            df["early_attrition_cost"]
            * df["hires"]
        ).sum()
    ]
})

fig_cost = px.bar(
    cost_breakdown,
    x="Cost category",
    y="Cost",
    title="Total conventional recruitment costs",
    labels={
        "Cost": "Cost (£)",
        "Cost category": "Cost category"
    }
)

st.plotly_chart(
    fig_cost,
    use_container_width=True
)


st.divider()


# =====================================
# COST BY REPORTING PERIOD
# =====================================

st.subheader("Recruitment Costs by Reporting Period")

period_costs = (
    df.groupby("period", as_index=False)["total_cost"]
    .sum()
)

fig_period = px.line(
    period_costs,
    x="period",
    y="total_cost",
    markers=True,
    title="Total recruitment cost by period",
    labels={
        "period": "Reporting period",
        "total_cost": "Total cost (£)"
    }
)

st.plotly_chart(
    fig_period,
    use_container_width=True
)


st.divider()


# =====================================
# SAVED ASSESSMENT RECORDS
# =====================================

st.subheader("Saved Assessment Records")

display_columns = [
    "role_family",
    "period",
    "hires",
    "days_to_fill",
    "cost_per_hire",
    "total_cost",
    "early_attrition_rate"
]

display_df = df[display_columns].copy()

display_df = display_df.rename(columns={
    "role_family": "Role family",
    "period": "Period",
    "hires": "Hires",
    "days_to_fill": "Days to fill",
    "cost_per_hire": "Cost per hire (£)",
    "total_cost": "Total cost (£)",
    "early_attrition_rate": "Early attrition rate"
})

display_df["Early attrition rate"] = (
    display_df["Early attrition rate"] * 100
).round(1).astype(str) + "%"

st.dataframe(
    display_df,
    use_container_width=True,
    hide_index=True
)


# =====================================
# IMPORTANT ASSUMPTIONS
# =====================================

st.info(
    "These figures represent the modeled conventional "
    "recruitment baseline. Older assessments without "
    "stored calculated results are recalculated using "
    "the current model. No Proven savings or outcomes "
    "are implied."
)

st.caption(
    "Proven | Impact · Estimates based on recorded "
    "employer-provided figures and model assumptions."
)


# =====================================
# PDF REPORT GENERATION
# =====================================

st.divider()

st.subheader("Generate PDF Report")

st.write(
    "Select a saved assessment to generate a downloadable "
    "recruitment cost report."
)

assessment_options = {
    f"Assessment #{item['id']} - {item['role_family']} ({item['period']})":
    item
    for item in assessments
}

selected_label = st.selectbox(
    "Choose an assessment",
    list(assessment_options.keys())
)

selected_assessment = assessment_options[selected_label]

if st.button(
    "Generate PDF Report",
    type="primary"
):

    try:

        import json

        stored_results = selected_assessment.get("results_json")

        if stored_results:
            selected_results = json.loads(stored_results)
        else:
            selected_results = calculate_recruitment_costs(
                selected_assessment
            )

        report_path = (
            Path(__file__).resolve().parent.parent
            / "reports"
            / f"assessment_{selected_assessment['id']}.pdf"
        )

        generate_pdf_report(
            selected_assessment,
            selected_results,
            report_path
        )

        with open(report_path, "rb") as pdf_file:
            pdf_bytes = pdf_file.read()

        st.success("Your PDF report has been generated.")

        st.download_button(
            label="Download PDF Report",
            data=pdf_bytes,
            file_name=report_path.name,
            mime="application/pdf"
        )

    except Exception as error:
        st.error(f"Unable to generate PDF report: {error}")
