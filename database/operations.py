
import json

from database.database import get_connection


def save_assessment(data, results):
    """Save aggregate recruitment inputs and calculated results."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO assessments (
                role_family,
                period,
                hires,
                annual_salary,
                days_to_fill,
                external_recruiting_cost,
                internal_recruiting_cost,
                interview_hours_per_hire,
                loaded_hourly_rate,
                onboarding_cost_per_hire,
                project_delay_cost,
                early_attrition_rate,
                results_json
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                data["role_family"],
                data["period"],
                data["hires"],
                data["annual_salary"],
                data["days_to_fill"],
                data["external_recruiting_cost"],
                data["internal_recruiting_cost"],
                data["interview_hours_per_hire"],
                data["loaded_hourly_rate"],
                data["onboarding_cost_per_hire"],
                data.get("project_delay_cost", 0),
                data.get("early_attrition_rate", 0),
                json.dumps(results)
            )
        )

        return cursor.lastrowid


def get_assessments():
    """Retrieve saved assessments."""

    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT *
            FROM assessments
            ORDER BY created_at DESC
            """
        )

        return [dict(row) for row in cursor.fetchall()]
