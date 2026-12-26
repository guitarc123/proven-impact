
"""
Proven | Impact
Recruitment Cost Model

Calculates the employer's conventional
recruitment costs using the project brief.
"""


def calculate_cost_per_hire(
    external_recruiting_cost,
    internal_recruiting_cost,
    hires
):
    if hires <= 0:
        raise ValueError("Hires must be greater than zero.")

    return (
        external_recruiting_cost + internal_recruiting_cost
    ) / hires


def calculate_interview_cost_per_hire(
    interview_hours_per_hire,
    loaded_hourly_rate
):
    return interview_hours_per_hire * loaded_hourly_rate


def calculate_vacancy_cost_per_hire(
    annual_salary,
    days_to_fill,
    value_multiplier=1.0
):
    if annual_salary < 0 or days_to_fill < 0:
        raise ValueError("Salary and days cannot be negative.")

    daily_value = (annual_salary * value_multiplier) / 260

    return days_to_fill * daily_value


def calculate_early_attrition_cost(
    early_attrition_rate,
    cost_per_hire,
    onboarding_cost_per_hire
):
    if not 0 <= early_attrition_rate <= 1:
        raise ValueError("Attrition rate must be between 0 and 1.")

    return early_attrition_rate * (
        cost_per_hire + onboarding_cost_per_hire
    )


def calculate_total_cost(
    hires,
    cost_per_hire,
    interview_cost_per_hire,
    vacancy_cost_per_hire,
    onboarding_cost_per_hire,
    early_attrition_cost=0
):
    if hires <= 0:
        raise ValueError("Hires must be greater than zero.")

    return hires * (
        cost_per_hire
        + interview_cost_per_hire
        + vacancy_cost_per_hire
        + onboarding_cost_per_hire
        + early_attrition_cost
    )


def calculate_recruitment_costs(data):
    """
    Calculate the complete conventional recruitment baseline.

    data must contain the required recruitment fields.
    """

    cost_per_hire = calculate_cost_per_hire(
        data["external_recruiting_cost"],
        data["internal_recruiting_cost"],
        data["hires"]
    )

    interview_cost = calculate_interview_cost_per_hire(
        data["interview_hours_per_hire"],
        data["loaded_hourly_rate"]
    )

    vacancy_cost = calculate_vacancy_cost_per_hire(
        data["annual_salary"],
        data["days_to_fill"],
        data.get("value_multiplier", 1.0)
    )

    attrition_cost = calculate_early_attrition_cost(
        data.get("early_attrition_rate", 0),
        cost_per_hire,
        data["onboarding_cost_per_hire"]
    )

    total_cost = calculate_total_cost(
        data["hires"],
        cost_per_hire,
        interview_cost,
        vacancy_cost,
        data["onboarding_cost_per_hire"],
        attrition_cost
    )

    return {
        "cost_per_hire": cost_per_hire,
        "interview_cost_per_hire": interview_cost,
        "vacancy_cost_per_hire": vacancy_cost,
        "early_attrition_cost": attrition_cost,
        "total_cost": total_cost
    }
