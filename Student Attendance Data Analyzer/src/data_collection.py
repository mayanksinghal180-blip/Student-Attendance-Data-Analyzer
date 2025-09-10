import pandas as pd

def load_attendance_data(filepath):
    """Load attendance data from a CSV or Excel file."""
    return pd.read_csv(filepath)
