import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime, timedelta

# Configure the page
st.set_page_config(page_title="Student Attendance Analyzer", layout="wide")

# Add a try-except block around the entire app
try:
    st.title("📊 Student Attendance Data Analyzer")
    st.write("Welcome to the Student Attendance Analysis Dashboard!")

    # Import other modules only after confirming Streamlit works
    from src.data_cleaning import clean_attendance_data
    from src.data_exploration import summarize_attendance
    from src.visualization import plot_attendance_trends
    from src.insights import generate_insights

    # File upload section
    st.subheader("📁 Data Input")
    uploaded_file = st.file_uploader("Upload your attendance CSV file", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
        st.success("File uploaded successfully!")
    else:
        st.info("Using sample data...")
        df = pd.read_csv("data/attendance_sample.csv")

    if not df.empty:
        # Show raw data
        with st.expander("🔍 View Raw Data"):
            st.dataframe(df.head())

        # Clean data
        df = clean_attendance_data(df)
        st.success("Data cleaned successfully!")

        # Sidebar filters
        with st.sidebar:
            st.header("🔍 Filters")
            
            # Student filter
            student_options = sorted(df["student_id"].unique().tolist())
            selected_students = st.multiselect(
                "Select Students",
                student_options,
                default=student_options[:10]  # Default to first 10 students
            )

            # Gender filter
            if "gender" in df.columns:
                gender_options = sorted(df["gender"].unique().tolist())
                selected_gender = st.multiselect(
                    "Select Gender",
                    gender_options,
                    default=gender_options
                )
            else:
                selected_gender = []

            # Date range filter
            date_min = pd.to_datetime(df["date"].min())
            date_max = pd.to_datetime(df["date"].max())
            selected_dates = st.date_input(
                "Select Date Range",
                [date_min.date(), date_max.date()],
                min_value=date_min.date(),
                max_value=date_max.date()
            )

        # Apply filters
        filtered_df = df[df["student_id"].isin(selected_students)]
        if selected_gender and "gender" in df.columns:
            filtered_df = filtered_df[filtered_df["gender"].isin(selected_gender)]
        filtered_df = filtered_df[
            (pd.to_datetime(filtered_df["date"]) >= pd.to_datetime(selected_dates[0])) &
            (pd.to_datetime(filtered_df["date"]) <= pd.to_datetime(selected_dates[1]))
        ]

        # Analysis sections
        st.header("📈 Analysis Results")

        # Summary statistics
        summary = summarize_attendance(filtered_df)
        
        # Display in columns
        col1, col2, col3 = st.columns(3)
        
        with col1:
            overall_rate = (filtered_df['status_num'].mean() * 100)
            st.metric(
                "Overall Attendance Rate",
                f"{overall_rate:.1f}%"
            )
        
        with col2:
            st.metric(
                "Total Students",
                len(filtered_df['student_id'].unique())
            )
        
        with col3:
            student_rates = filtered_df.groupby('student_id')['status_num'].mean()
            top_student = student_rates.idxmax()
            top_rate = student_rates.max() * 100
            st.metric(
                "Top Performer",
                f"{top_student}: {top_rate:.1f}%"
            )

        # Visualizations
        st.header("📊 Visualizations")
        tab1, tab2, tab3 = st.tabs(["📈 Trends", "📊 Distribution", "🗺️ Heatmap"])
        
        with tab1:
            figures = plot_attendance_trends(filtered_df)
            for fig in figures:
                st.pyplot(fig)
                plt.close(fig)

        with tab2:
            fig, ax = plt.subplots(figsize=(10, 6))
            sns.histplot(data=filtered_df, x='status_num', bins=3)
            plt.title('Distribution of Attendance Status')
            st.pyplot(fig)
            plt.close(fig)

        with tab3:
            fig, ax = plt.subplots(figsize=(12, 6))
            pivot = filtered_df.pivot_table(
                index="student_id",
                columns=pd.to_datetime(filtered_df["date"]).dt.strftime('%Y-%m-%d'),
                values="status_num",
                aggfunc="first"
            )
            sns.heatmap(pivot, cmap="YlGnBu", ax=ax)
            plt.title("Attendance Heatmap")
            st.pyplot(fig)
            plt.close(fig)

        # Insights
        st.header("💡 Insights & Recommendations")
        insights = generate_insights(filtered_df)
        for i, insight in enumerate(insights, 1):
            st.info(f"{i}. {insight}")

        # Download section
        st.header("📥 Export Data")
        col1, col2 = st.columns(2)
        
        with col1:
            csv = filtered_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                "📥 Download Data (CSV)",
                csv,
                "filtered_attendance.csv",
                "text/csv"
            )
        
        with col2:
            report = f"""Attendance Analysis Summary
Period: {selected_dates[0]} to {selected_dates[1]}
Total Students: {len(filtered_df['student_id'].unique())}
Overall Attendance: {summary['overall_attendance']:.1f}%

Top Performers:
{chr(10).join(f'- {id}: {rate:.1f}%' for id, rate in list(summary['top_5_students'].items())[:3])}

Absenteeism by Weekday:
{chr(10).join(f'- {day}: {count} absences' for day, count in summary['absent_by_weekday'].items())}

Key Insights:
{chr(10).join(f'- {insight}' for insight in insights)}
"""
            st.download_button(
                "📄 Download Report",
                report,
                "attendance_report.txt",
                "text/plain"
            )

except Exception as e:
    st.error(f"An error occurred: {str(e)}")
    st.error("Please check your data format and try again.")
    st.exception(e)  # This will show the full error message and stack trace
