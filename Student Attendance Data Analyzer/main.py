from src.data_collection import load_attendance_data
from src.data_cleaning import clean_attendance_data
from src.data_exploration import summarize_attendance
from src.visualization import plot_attendance_trends
from src.insights import generate_insights

if __name__ == "__main__":
    # Example usage
    df = load_attendance_data("data/attendance_sample.csv")
    df = clean_attendance_data(df)
    summary = summarize_attendance(df)
    plot_attendance_trends(df)
    insights = generate_insights(df)
    print("Summary:", summary)
    print("Insights:", insights)
