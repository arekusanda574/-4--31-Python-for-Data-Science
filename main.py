import time
import pandas as pd
from sqlalchemy import create_engine
DB_USER = 'user'
DB_PASSWORD = 'user_password'
DB_HOST = '127.0.0.1'
DB_PORT = '3306'
DB_NAME = 'my_database'

connection_string = f"mysql+mysqlconnector://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
engine = create_engine(connection_string)


def get_titanic_data():
    max_retries = 10
    retry_delay = 10

    for attempt in range(1, max_retries + 1):
        try:
            print(f"Спроба підключення {attempt}/{max_retries}...")
            query = "SELECT * FROM titanic;"
            df = pd.read_sql(query, engine)
            print("Успішно підключено! Дані завантажено.")
            return df

        except Exception as e:
            print(f"Помилка підключення: База даних ще не готова.")
            if attempt < max_retries:
                print(f"Очікування {retry_delay} секунд перед наступною спробою...\n")
                time.sleep(retry_delay)
            else:
                print("Вичерпано ліміт спроб підключення.")
                raise e


if __name__ == "__main__":
    df = get_titanic_data()



    if df is not None:
        print(f"\nРозмір датафрейму: {df.shape}")
        print("\nПерші 5 рядків:")
        print(df.head())