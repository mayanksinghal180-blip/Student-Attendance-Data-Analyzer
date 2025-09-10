import pandas as pd

def clean_attendance_data(df):
    """Clean and preprocess the attendance DataFrame."""
    # Drop rows with missing student_id or date
    df = df.dropna(subset=["student_id", "date"])

    # Fill missing status with 'Absent' (conservative)
    df["status"] = df["status"].fillna("Absent")

    # Convert status to numeric: Present=1, Late=0.5, Absent=0
    status_map = {"Present": 1, "Late": 0.5, "Absent": 0, "P": 1, "A": 0, "L": 0.5}
    df["status_num"] = df["status"].map(status_map)

    # Format date column to datetime
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.dropna(subset=["date"])  # Drop rows with invalid dates

    # Ensure student_id is string
    df["student_id"] = df["student_id"].astype(str)

    return df
