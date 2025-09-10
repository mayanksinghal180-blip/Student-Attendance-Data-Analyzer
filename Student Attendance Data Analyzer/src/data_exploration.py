import pandas as pd

def summarize_attendance(df):
    """Summarize attendance data (percentages, top/bottom students, etc.)."""
    summary = {}

    # Overall attendance percentage per student
    student_attendance = df.groupby("student_id")["status_num"].mean() * 100
    summary["attendance_per_student"] = student_attendance.round(2).to_dict()

    # Overall attendance rate
    summary["overall_attendance"] = float(df["status_num"].mean() * 100)

    # Top 5 students with highest attendance
    top5 = student_attendance.sort_values(ascending=False).head(5)
    summary["top_5_students"] = top5.round(2).to_dict()

    # Bottom 5 students with lowest attendance
    bottom5 = student_attendance.sort_values().head(5)
    summary["bottom_5_students"] = bottom5.round(2).to_dict()

    # Absenteeism patterns: by weekday
    df["weekday"] = pd.to_datetime(df["date"]).dt.day_name()
    weekday_absent = df[df["status_num"] == 0].groupby("weekday").size()
    summary["absent_by_weekday"] = weekday_absent.to_dict()

    # Monthly attendance trends
    df["month"] = pd.to_datetime(df["date"]).dt.to_period("M")
    monthly_attendance = df.groupby("month")["status_num"].mean() * 100
    summary["monthly_attendance"] = {str(k): float(v) for k, v in monthly_attendance.round(2).items()}

    # Attendance status distribution
    status_dist = df["status"].value_counts()
    summary["status_distribution"] = status_dist.to_dict()

    return summary
