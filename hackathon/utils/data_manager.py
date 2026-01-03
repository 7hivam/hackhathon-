import pandas as pd
import os
import json

DATA_FILE = "interview_data.json"

def load_data():
    """Loads interview history from JSON file."""
    columns = ["candidate_name", "date", "role", "total_score", "technical_score", "communication_score", "problem_solving_score"]
    if not os.path.exists(DATA_FILE):
        return pd.DataFrame(columns=columns)
    
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
        df = pd.DataFrame(data)
        # Ensure new columns exist
        if 'candidate_name' not in df.columns:
            df['candidate_name'] = 'Unknown Candidate'
        return df
    except:
        return pd.DataFrame(columns=columns)

def save_interview(record):
    """Saves a new interview record."""
    df = load_data()
    new_df = pd.DataFrame([record])
    df = pd.concat([df, new_df], ignore_index=True)
    
    with open(DATA_FILE, 'w') as f:
        json.dump(df.to_dict('records'), f, default=str)

def get_stats():
    """Returns basic stats for the dashboard."""
    df = load_data()
    if df.empty:
        return {
            "total_interviews": 0,
            "avg_score": 0,
            "highest_score": 0
        }
    return {
        "total_interviews": len(df),
        "avg_score": round(df['total_score'].mean(), 1),
        "highest_score": round(df['total_score'].max(), 1)
    }
