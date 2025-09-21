import sqlite3
import pandas as pd
import numpy as np
from faker import Faker
import random
from datetime import datetime, timedelta

fake = Faker()

def generate_mental_health_data(n_rows=1000):
    """Generate synthetic mental health data"""
    
    data = []
    
    for i in range(n_rows):
        # Demographics
        age = random.randint(18, 80)
        gender = random.choice(['Male', 'Female', 'Non-binary', 'Prefer not to say'])
        
        # Mental health conditions (can have multiple)
        conditions = []
        if random.random() < 0.15:  # 15% have ADHD
            conditions.append('ADHD')
        if random.random() < 0.20:  # 20% have anxiety
            conditions.append('Anxiety')
        if random.random() < 0.12:  # 12% have depression
            conditions.append('Depression')
        if random.random() < 0.08:  # 8% have bipolar
            conditions.append('Bipolar')
        if random.random() < 0.05:  # 5% have PTSD
            conditions.append('PTSD')
        
        primary_condition = conditions[0] if conditions else 'None'
        
        # Severity scores (1-10 scale)
        anxiety_score = random.randint(1, 10) if 'Anxiety' in conditions else random.randint(1, 5)
        depression_score = random.randint(1, 10) if 'Depression' in conditions else random.randint(1, 4)
        stress_level = random.randint(1, 10)
        
        # Treatment and lifestyle
        therapy_sessions = random.randint(0, 52) if conditions else random.randint(0, 10)
        medication = random.choice(['Yes', 'No']) if conditions else 'No'
        exercise_hours = round(random.uniform(0, 15), 1)
        sleep_hours = round(random.uniform(4, 12), 1)
        
        # Outcomes
        quality_of_life = random.randint(1, 10)
        
        # Date
        assessment_date = fake.date_between(start_date='-2y', end_date='today')
        
        data.append({
            'patient_id': f'P{i+1:04d}',
            'age': age,
            'gender': gender,
            'primary_condition': primary_condition,
            'anxiety_score': anxiety_score,
            'depression_score': depression_score,
            'stress_level': stress_level,
            'therapy_sessions': therapy_sessions,
            'medication': medication,
            'exercise_hours_week': exercise_hours,
            'sleep_hours_avg': sleep_hours,
            'quality_of_life': quality_of_life,
            'assessment_date': assessment_date
        })
    
    return pd.DataFrame(data)

def create_database():
    """Create SQLite database with mental health data"""
    
    # Generate data
    df = generate_mental_health_data(1000)
    
    # Create database
    conn = sqlite3.connect('mental_health.db')
    
    # Save to database
    df.to_sql('mental_health_data', conn, if_exists='replace', index=False)
    
    print(f"Database created with {len(df)} rows")
    print(f"Columns: {list(df.columns)}")
    print("\nSample data:")
    print(df.head())
    
    conn.close()
    return df

if __name__ == "__main__":
    create_database()