import os

def save_data(df):
    folder_path = "data/processed"
    os.makedirs(folder_path, exist_ok=True)
    file_path = os.path.join(folder_path, "weather_data_last_7_days.csv")
    df.to_csv(file_path, index=False)
    
    return file_path