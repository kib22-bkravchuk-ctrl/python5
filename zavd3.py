import json

def task_3_read_json():
    file_name = "data.json"

    print("Програма 3: Читання даних з JSON-файлу...")
    print("-" * 50)

    try:
        with open(file_name, "r", encoding="utf-8") as f:
            loaded_data = json.load(f)

            for last_name, info in loaded_data.items():
                first_name = info[0]
                patronymic = info[1]
                birth_year = info[2]
                
                print(f"ПІБ: {last_name} {first_name} {patronymic}")
                print(f"Рік народження: {birth_year}")
                print("-" * 20)
                
    except FileNotFoundError:
        print(f"Помилка: Файл '{file_name}' не знайдено. Спочатку запустіть Програму 2.")
    except Exception as e:
        print(f"Виникла помилка: {e}")

if __name__ == "__main__":
    task_3_read_json()