import pandas as pd
def generate_insights(df):
    """Analyze data and return actionable insights."""
    insights = []

    # Calculate overall metrics
    df["weekday"] = pd.to_datetime(df["date"]).dt.day_name()
    overall_attendance = df["status_num"].mean() * 100
    
    # Analyze attendance trends
    weekday_attendance = df.groupby("weekday")["status_num"].mean() * 100
    worst_day = weekday_attendance.idxmin()
    worst_day_rate = weekday_attendance.min()
    best_day = weekday_attendance.idxmax()
    best_day_rate = weekday_attendance.max()
    
    # Overall attendance insight
    if overall_attendance >= 90:
        insights.append(f"Overall attendance is excellent at {overall_attendance:.1f}%! Keep up the good work.")
    elif overall_attendance >= 80:
        insights.append(f"Overall attendance is good at {overall_attendance:.1f}%, but there's room for improvement.")
    else:
        insights.append(f"Overall attendance needs attention at {overall_attendance:.1f}%. Consider implementing attendance improvement strategies.")

    # Weekday pattern insights
    insights.append(f"Attendance is highest on {best_day}s ({best_day_rate:.1f}%) and lowest on {worst_day}s ({worst_day_rate:.1f}%). "
                   f"Consider investigating factors affecting {worst_day} attendance.")

    # Identify at-risk students (attendance < 75%)
    student_attendance = df.groupby("student_id")["status_num"].mean() * 100
    at_risk = student_attendance[student_attendance < 75].sort_values()
    
    if not at_risk.empty:
        at_risk_str = ", ".join(at_risk.index[:5])  # Show only first 5 to keep it manageable
        at_risk_count = len(at_risk)
        if at_risk_count > 5:
            at_risk_str += f" and {at_risk_count - 5} others"
        insights.append(f"🚨 Attention needed: {at_risk_count} students have attendance below 75%: {at_risk_str}")
        
        # Add specific recommendations based on the number of at-risk students
        if at_risk_count > len(student_attendance) * 0.2:  # If more than 20% are at risk
            insights.append("📋 Recommended Actions for Large At-Risk Group:")
            insights.append("- Conduct a school-wide attendance awareness campaign")
            insights.append("- Review and adjust school attendance policies")
            insights.append("- Organize parent-teacher meetings to address systemic issues")
        else:
            insights.append("📋 Recommended Actions for Individual Support:")
            insights.append("- Schedule individual meetings with at-risk students and their parents")
            insights.append("- Implement personalized attendance improvement plans")
            insights.append("- Consider peer mentoring programs for support")

    # Identify improving and declining trends
    recent_week = df[pd.to_datetime(df["date"]) >= pd.to_datetime(df["date"]).max() - pd.Timedelta(days=7)]
    improving_students = []
    declining_students = []
    
    for student in df["student_id"].unique():
        old_attendance = df[df["student_id"] == student]["status_num"].mean() * 100
        recent_attendance = recent_week[recent_week["student_id"] == student]["status_num"].mean() * 100
        if pd.notnull(recent_attendance):  # Only consider if we have recent data
            if recent_attendance - old_attendance >= 10:
                improving_students.append(student)
            elif old_attendance - recent_attendance >= 10:
                declining_students.append(student)
    
    if improving_students:
        insights.append(f"📈 {len(improving_students)} students showing significant improvement in attendance recently!")
    
    if declining_students:
        insights.append(f"📉 {len(declining_students)} students showing declining attendance trends - early intervention recommended.")

    # Add positive reinforcement strategies
    insights.append("\n💡 Recommended Strategies for Attendance Improvement:")
    insights.append("1. Implement a reward system for consistent attendance")
    insights.append("2. Send automated attendance reports to parents weekly")
    insights.append("3. Create engaging morning activities to encourage punctuality")
    insights.append("4. Recognize and celebrate students with improved attendance")
    insights.append("5. Establish clear communication channels for reporting absences")

    return insights
