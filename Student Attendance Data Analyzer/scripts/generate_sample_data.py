"""Generate sample attendance data for 200 students."""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_data(output_path):
    """Generate realistic attendance data for 200 students."""
    # Parameters
    n_students = 200
    start_date = datetime(2025, 8, 1)  # Start of academic year
    end_date = datetime(2025, 9, 6)    # Current date
    
    # Generate student IDs and names
    student_ids = [f"STU{i:03d}" for i in range(1, n_students + 1)]
    
    # Generate dates (excluding weekends)
    dates = []
    current_date = start_date
    while current_date <= end_date:
        if current_date.weekday() < 5:  # Monday = 0, Friday = 4
            dates.append(current_date)
        current_date += timedelta(days=1)
    
    # Create attendance records
    records = []
    
    # Define attendance patterns
    regular_students = int(n_students * 0.7)     # 70% regular attendance
    occasional_absent = int(n_students * 0.2)     # 20% occasional absences
    frequent_absent = n_students - regular_students - occasional_absent  # 10% frequent absences
    
    for student_id in student_ids:
        # Assign attendance pattern
        if len(records) < regular_students:
            absent_prob = 0.05  # 5% chance of absence
            late_prob = 0.1    # 10% chance of being late
        elif len(records) < (regular_students + occasional_absent):
            absent_prob = 0.15  # 15% chance of absence
            late_prob = 0.15   # 15% chance of being late
        else:
            absent_prob = 0.3   # 30% chance of absence
            late_prob = 0.2    # 20% chance of being late
            
        for date in dates:
            rand = random.random()
            if rand < absent_prob:
                status = "Absent"
                status_num = 0
            elif rand < (absent_prob + late_prob):
                status = "Late"
                status_num = 0.5
            else:
                status = "Present"
                status_num = 1
                
            records.append({
                "student_id": student_id,
                "date": date,
                "status": status,
                "status_num": status_num
            })
    
    # Create DataFrame
    df = pd.DataFrame(records)
    
    # Save to CSV
    df.to_csv(output_path, index=False)
    print(f"Generated attendance data for {n_students} students saved to {output_path}")

if __name__ == "__main__":
    output_path = "../data/attendance_sample.csv"
    generate_sample_data(output_path)
