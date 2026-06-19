import json
import os
from datetime import datetime, timedelta

FILE_NAME = 'weather.json'

def load_data():
    """Загружает данные из JSON-файла."""
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_data(data):
    """Сохраняет данные в JSON-файл."""
    with open(FILE_NAME, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def add_record():
    """Добавляет запись за сегодня с указанием температуры и описания."""
    try:
        # Получаем сегодняшнюю дату
        today = datetime.now().strftime('%Y-%m-%d')
        
        # Запрашиваем температуру
        temp_str = input("Введите температуру: ")
        temperature = float(temp_str)
        
        # Запрашиваем описание
        description = input("Введите описание погоды: ")
        
        # Загружаем существующие данные
        data = load_data()
        
        # Проверяем, есть ли уже запись за сегодня
        for record in data:
            if record.get('date') == today:
                # Обновляем существующую запись
                record['temperature'] = temperature
                record['description'] = description
                save_data(data)
                print("Запись обновлена!")
                return
        
        # Если записи за сегодня нет, создаем новую
        new_record = {
            "date": today,
            "temperature": temperature,
            "description": description
        }
        data.append(new_record)
        save_data(data)
        print("Запись добавлена!")
        
    except ValueError:
        print("Ошибка: Введите корректное число для температуры!")
    except Exception as e:
        print(f"Ошибка: {e}")

def show_all():
    """Выводит все записи."""
    data = load_data()
    if not data:
        print("Нет записей в дневнике.")
        return
    
    print("\n=== Все записи ===")
    # Сортируем записи по дате (от новых к старым)
    sorted_data = sorted(data, key=lambda x: x.get('date', ''), reverse=True)
    
    for record in sorted_data:
        date = record.get('date', 'Нет даты')
        temperature = record.get('temperature', 'Нет данных')
        description = record.get('description', 'Нет описания')
        print(f"{date} | {temperature}°C | {description}")

def show_last_week():
    """Выводит записи за последние 7 дней."""
    data = load_data()
    if not data:
        print("Нет записей в дневнике.")
        return
    
    # Вычисляем дату 7 дней назад
    today = datetime.now()
    week_ago = today - timedelta(days=7)
    
    # Фильтруем записи за последние 7 дней
    week_records = []
    for record in data:
        try:
            record_date = datetime.strptime(record.get('date', ''), '%Y-%m-%d')
            if record_date >= week_ago and record_date <= today:
                week_records.append(record)
        except ValueError:
            # Если дата в неправильном формате, пропускаем запись
            continue
    
    if not week_records:
        print("Нет записей за последние 7 дней.")
        return
    
    print("\n=== Записи за последние 7 дней ===")
    # Сортируем записи по дате (от новых к старым)
    sorted_records = sorted(week_records, key=lambda x: x.get('date', ''), reverse=True)
    
    for record in sorted_records:
        date = record.get('date', 'Нет даты')
        temperature = record.get('temperature', 'Нет данных')
        description = record.get('description', 'Нет описания')
        print(f"{date} | {temperature}°C | {description}")

def show_menu():
    """Показывает меню и обрабатывает выбор пользователя."""
    while True:
        print("\n=== Дневник погоды ===")
        print("1. Добавить запись")
        print("2. Показать все записи")
        print("3. Показать записи за неделю")
        print("0. Выход")
        
        choice = input("Выберите действие: ")
        
        if choice == '1':
            add_record()
        elif choice == '2':
            show_all()
        elif choice == '3':
            show_last_week()
        elif choice == '0':
            print("До свидания!")
            break
        else:
            print("Неверный выбор!")

if __name__ == '__main__':
    show_menu()