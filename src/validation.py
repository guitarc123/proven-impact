
import pandas as pd
import re

MAX_FILE_SIZE = 2 * 1024 * 1024

REQUIRED_COLUMNS = [
    "role_family",
    "period",
    "hires",
    "annual_salary",
    "days_to_fill",
    "external_recruiting_cost",
    "internal_recruiting_cost",
    "interview_hours_per_hire",
    "loaded_hourly_rate",
    "onboarding_cost_per_hire"
]

OPTIONAL_COLUMNS = [
    "project_delay_cost",
    "early_attrition_rate"
]

NUMERIC_COLUMNS = [
    "hires",
    "annual_salary",
    "days_to_fill",
    "external_recruiting_cost",
    "internal_recruiting_cost",
    "interview_hours_per_hire",
    "loaded_hourly_rate",
    "onboarding_cost_per_hire",
    "project_delay_cost",
    "early_attrition_rate"
]

PERSONAL_DATA_PATTERNS = [
    r"(^|_)name($|_)",
    r"(^|_)email($|_)",
    r"candidate",
    r"employee",
    r"(^|_)person($|_)",
    r"(^|_)phone($|_)",
    r"(^|_)address($|_)",
    r"(^|_)dob($|_)",
    r"(^|_)ssn($|_)",
    r"(^|_)national_id($|_)"
]


def check_personal_data(columns):
    """Reject columns that may contain personal information."""

    flagged = []

    for column in columns:
        normalized = re.sub(
            r"[^a-z0-9]+", "_", str(column).lower()
        ).strip("_")

        if any(
            re.search(pattern, normalized)
            for pattern in PERSONAL_DATA_PATTERNS
        ):
            flagged.append(column)

    return flagged


def validate_dataframe(df):
    """Validate aggregate recruitment data."""

    errors = []

    if df.empty:
        return ["The CSV file contains no data rows."]

    # Check personal information columns
    flagged = check_personal_data(df.columns)

    if flagged:
        errors.append(
            "Personal-data columns are not permitted: "
            + ", ".join(flagged)
        )

    # Check required columns
    missing = [
        column for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing:
        errors.append(
            "Missing required columns: "
            + ", ".join(missing)
        )

    if errors:
        return errors

    # Check text fields
    for column in ["role_family", "period"]:
        if df[column].isna().any():
            errors.append(
                f"{column} contains empty values."
            )
        elif df[column].astype(str).str.strip().eq("").any():
            errors.append(
                f"{column} contains blank values."
            )

    # Check numeric fields
    for column in NUMERIC_COLUMNS:
        if column not in df.columns:
            continue

        converted = pd.to_numeric(
            df[column], errors="coerce"
        )

        if converted.isna().any():
            errors.append(
                f"{column} must contain valid numbers."
            )
            continue

        if (converted < 0).any():
            errors.append(
                f"{column} cannot contain negative values."
            )

        df[column] = converted

    # Hires must be positive whole numbers
    if "hires" in df.columns:
        if (
            df["hires"].notna().all()
            and (
                (df["hires"] <= 0)
                | (df["hires"] % 1 != 0)
            ).any()
        ):
            errors.append(
                "Hires must be positive whole numbers."
            )

    # Attrition rate must be between 0 and 1
    if "early_attrition_rate" in df.columns:
        rates = df["early_attrition_rate"].dropna()

        if ((rates < 0) | (rates > 1)).any():
            errors.append(
                "Early attrition rate must be between 0 and 1."
            )

    return errors


def validate_csv(uploaded_file):
    """Check file size, read CSV and validate its contents."""

    if uploaded_file.size > MAX_FILE_SIZE:
        return None, ["CSV file exceeds the 2 MB limit."]

    try:
        df = pd.read_csv(uploaded_file)

    except (pd.errors.ParserError, UnicodeDecodeError):
        return None, [
            "Unable to read CSV. Check its format and encoding."
        ]

    except Exception:
        return None, ["Unable to process this CSV file."]

    errors = validate_dataframe(df)

    if errors:
        return None, errors

    return df, []
