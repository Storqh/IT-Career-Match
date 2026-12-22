"""
Idempotent PostgreSQL schema migration for missing columns discovered during QA.
Adds missing profile columns to `student_profiles` and `updated_at` to `jobs` and `applications`.
"""
import sys
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

load_dotenv(PROJECT_ROOT / ".env")

from database.connection_pool import close_db_pool, get_cursor


STATEMENTS = [
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS phone TEXT",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS address TEXT",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS university TEXT",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS graduation_year INTEGER",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS gpa REAL",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS linkedin TEXT",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS github TEXT",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS portfolio TEXT",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()",
    "ALTER TABLE student_profiles ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()",
    "ALTER TABLE jobs ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()",
    "ALTER TABLE applications ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP WITHOUT TIME ZONE DEFAULT NOW()",
]


def run_migration() -> None:
    """Apply schema additions safely."""
    try:
        with get_cursor(commit=True) as cur:
            for stmt in STATEMENTS:
                cur.execute(stmt)
        print(f"Schema migration complete ({len(STATEMENTS)} statements verified).")
    finally:
        close_db_pool()


if __name__ == "__main__":
    run_migration()
