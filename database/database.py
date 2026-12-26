
import sqlite3
from pathlib import Path

# =====================================
# PROVEN | IMPACT
# SQLite Database Configuration
# =====================================

BASE_DIR = Path(__file__).resolve().parent
DATABASE_PATH = BASE_DIR / "proven_impact.db"


def get_connection():
    """Create a connection to the SQLite database."""

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database():
    """Create tables and safely migrate existing assessments."""

    with get_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role_family TEXT NOT NULL,
                period TEXT NOT NULL,
                hires INTEGER NOT NULL,
                annual_salary REAL NOT NULL,
                days_to_fill REAL NOT NULL,
                external_recruiting_cost REAL NOT NULL,
                internal_recruiting_cost REAL NOT NULL,
                interview_hours_per_hire REAL NOT NULL,
                loaded_hourly_rate REAL NOT NULL,
                onboarding_cost_per_hire REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS access_codes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                code_hash TEXT NOT NULL UNIQUE,
                is_used INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                used_at TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS snapshot_leads (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT NOT NULL,
                consent_given INTEGER NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS assumptions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                assumption_name TEXT NOT NULL,
                assumption_value REAL NOT NULL,
                source TEXT,
                source_date TEXT,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # =====================================
        # SAFE DATABASE MIGRATION
        # =====================================

        existing_columns = {
            row["name"]
            for row in connection.execute(
                "PRAGMA table_info(assessments)"
            ).fetchall()
        }

        new_columns = {
            "project_delay_cost": "REAL NOT NULL DEFAULT 0",
            "early_attrition_rate": "REAL NOT NULL DEFAULT 0",
            "results_json": "TEXT"
        }

        for column_name, column_type in new_columns.items():

            if column_name not in existing_columns:
                connection.execute(
                    f"ALTER TABLE assessments "
                    f"ADD COLUMN {column_name} {column_type}"
                )

    print("Proven | Impact database initialized.")


if __name__ == "__main__":
    initialize_database()
