
import streamlit as st

from src.model import calculate_recruitment_costs
from database.operations import save_assessment


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Free Snapshot | Proven Impact",
    page_icon="📊",
    layout="wide"
)

st.title("Free Snapshot")

st.write(
    "Understand the cost of recruiting technical professionals."
)

st.info(
    "Enter your organisation's recruitment figures."
)


# =====================================
# ASSESSMENT INFORMATION
# =====================================

st.subheader("Assessment Information")

role_family = st.text_input(
    "Role family",
    value="Data Engineer"
)

period = st.text_input(
    "Reporting period",
    value="2026-Q4"
)

st.divider()


# =====================================
# RECRUITMENT INPUTS
# =====================================

st.subheader("Your Recruitment Figures")

col1, col2 = st.columns(2)

with col1:

    hires = st.number_input(
        "Hires per year",
        min_value=1,
        value=10
    )

    salary = st.number_input(
        "Average annual salary (£)",
        min_value=1,
        value=50000
    )

    days_to_fill = st.number_input(
        "Average days to fill",
        min_value=1,
        value=60
    )

    internal_cost = st.number_input(
        "Internal recruiting cost (£)",
        min_value=0,
        value=12000
    )

    project_delay_cost = st.number_input(
        "Project delay cost (£)",
        min_value=0,
        value=0,
        help="Optional aggregate project delay cost."
    )

with col2:

    recruiting_spend = st.number_input(
        "External recruiting spend (£)",
        min_value=0,
        value=20000
    )

    interview_hours = st.number_input(
        "Interview hours per hire",
        min_value=0,
        value=28
    )

    hourly_rate = st.number_input(
        "Loaded hourly rate (£)",
        min_value=0,
        value=70
    )

    onboarding_cost = st.number_input(
        "Onboarding cost per hire (£)",
        min_value=0,
        value=4500
    )

attrition_rate = st.slider(
    "Early attrition rate",
    min_value=0.0,
    max_value=1.0,
    value=0.15,
    step=0.01
)


# =====================================
# CALCULATE AND SAVE
# =====================================

st.divider()

if st.button(
    "Calculate Recruitment Costs",
    type="primary",
    use_container_width=True
):

    data = {
        "hires": hires,
        "annual_salary": salary,
        "days_to_fill": days_to_fill,
        "external_recruiting_cost": recruiting_spend,
        "internal_recruiting_cost": internal_cost,
        "interview_hours_per_hire": interview_hours,
        "loaded_hourly_rate": hourly_rate,
        "onboarding_cost_per_hire": onboarding_cost,
        "early_attrition_rate": attrition_rate,
        "project_delay_cost": project_delay_cost
    }

    assessment_data = {
        "role_family": role_family,
        "period": period,
        **data
    }

    try:

        results = calculate_recruitment_costs(data)

        assessment_id = save_assessment(
            assessment_data,
            results
        )

        st.success(
            f"Assessment saved successfully. Reference: {assessment_id}"
        )

        st.subheader("Your Recruitment Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Recruiting cost per hire",
            f"£{results['cost_per_hire']:,.2f}"
        )

        col2.metric(
            "Interview cost per hire",
            f"£{results['interview_cost_per_hire']:,.2f}"
        )

        col3.metric(
            "Vacancy cost per hire",
            f"£{results['vacancy_cost_per_hire']:,.2f}"
        )

        st.divider()

        st.subheader("Total Recruitment Cost")

        st.metric(
            "Estimated annual recruitment cost",
            f"£{results['total_cost']:,.2f}"
        )

        st.subheader("Cost Breakdown")

        st.dataframe(
            {
                "Cost category": [
                    "Recruiting cost per hire",
                    "Interview cost per hire",
                    "Vacancy cost per hire",
                    "Onboarding cost per hire",
                    "Early attrition cost per hire"
                ],
                "Amount (£)": [
                    results["cost_per_hire"],
                    results["interview_cost_per_hire"],
                    results["vacancy_cost_per_hire"],
                    onboarding_cost,
                    results["early_attrition_cost"]
                ]
            },
            use_container_width=True,
            hide_index=True
        )

    except (ValueError, KeyError) as error:

        st.error(f"Unable to calculate costs: {error}")

    except Exception as error:

        st.error(f"An unexpected error occurred: {error}")
