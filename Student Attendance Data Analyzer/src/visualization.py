"""Visualization functions for attendance data."""
import matplotlib.pyplot as plt
import seaborn as sns

def plot_attendance_trends(df):
    """Plot attendance trends over time and absenteeism by weekday."""
    figures = []
    
    # Attendance rate by date
    fig1, ax1 = plt.subplots(figsize=(10, 4))
    daily_attendance = df.groupby("date")["status_num"].mean()
    ax1.plot(daily_attendance.index, daily_attendance.values, marker='o')
    ax1.set_title("Attendance Rate Over Time")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Attendance Rate")
    plt.tight_layout()
    figures.append(fig1)

    # Heatmap: Student attendance by day
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    pivot = df.pivot_table(index="student_id", columns="date", values="status_num", aggfunc="mean")
    sns.heatmap(pivot, annot=True, cmap="YlGnBu", cbar_kws={"label": "Attendance (1=Present, 0.5=Late, 0=Absent)"}, ax=ax2)
    ax2.set_title("Student Attendance Heatmap")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Student ID")
    plt.tight_layout()
    figures.append(fig2)

    # Pie chart: Attendance status distribution
    fig3, ax3 = plt.subplots(figsize=(6, 6))
    status_counts = df["status"].value_counts()
    ax3.pie(status_counts, labels=status_counts.index, autopct="%1.1f%%", startangle=140)
    ax3.set_title("Attendance Status Distribution")
    plt.tight_layout()
    figures.append(fig3)

    # Absenteeism by weekday
    df["weekday"] = df["date"].dt.day_name()
    weekday_absent = df[df["status_num"] == 0]["weekday"].value_counts().reindex([
        "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"
    ], fill_value=0)
    fig4, ax4 = plt.subplots(figsize=(8, 4))
    sns.barplot(x=weekday_absent.index, y=weekday_absent.values, ax=ax4)
    ax4.set_title("Absenteeism by Weekday")
    ax4.set_xlabel("Weekday")
    ax4.set_ylabel("Number of Absences")
    plt.tight_layout()
    figures.append(fig4)
    
    return figures
