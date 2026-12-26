
import pandas as pd
import pytest

from src.validation import validate_dataframe


@pytest.fixture
def valid_data():
    return pd.DataFrame({
        "role_family": ["Data Engineer"],
        "period": ["2026-Q1"],
        "hires": [4],
        "annual_salary": [95000],
        "days_to_fill": [62],
        "external_recruiting_cost": [38000],
        "internal_recruiting_cost": [12000],
        "interview_hours_per_hire": [28],
        "loaded_hourly_rate": [70],
        "onboarding_cost_per_hire": [4500],
        "project_delay_cost": [20000],
        "early_attrition_rate": [0.15]
    })


def test_valid_data_is_accepted(valid_data):
    assert validate_dataframe(valid_data) == []


def test_missing_required_column_is_rejected(valid_data):
    valid_data.drop(columns=["hires"], inplace=True)

    errors = validate_dataframe(valid_data)

    assert any("Missing required columns" in error for error in errors)


def test_negative_values_are_rejected(valid_data):
    valid_data.loc[0, "annual_salary"] = -95000

    errors = validate_dataframe(valid_data)

    assert any("negative values" in error for error in errors)


def test_personal_data_columns_are_rejected(valid_data):
    valid_data["candidate_name"] = ["Example Person"]

    errors = validate_dataframe(valid_data)

    assert any("Personal-data columns" in error for error in errors)


def test_hires_must_be_whole_numbers(valid_data):
    valid_data.loc[0, "hires"] = 2.5

    errors = validate_dataframe(valid_data)

    assert any("whole numbers" in error for error in errors)


def test_attrition_rate_must_not_exceed_one(valid_data):
    valid_data.loc[0, "early_attrition_rate"] = 1.5

    errors = validate_dataframe(valid_data)

    assert any("between 0 and 1" in error for error in errors)
def test_hires_must_be_whole_numbers(valid_data):
    valid_data["hires"] = valid_data["hires"].astype(float)
    valid_data.loc[0, "hires"] = 2.5

    errors = validate_dataframe(valid_data)

    assert any("whole numbers" in error for error in errors)