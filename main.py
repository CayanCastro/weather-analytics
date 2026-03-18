from src.extract import get_weather_data
from src.transform import transform_data, filter_window_7_days
from src.load import save_data

def main():
    data = get_weather_data()

    if not data:
        print("Erro ao obter os dados.")
        return

    df = transform_data(data)
    df_filtered = filter_window_7_days(df)
    
    file_path = save_data(df_filtered)

    print("Pipeline executado com sucesso.")
    print(f"Total de registros: {len(df_filtered)}")


if __name__ == "__main__":
    main()