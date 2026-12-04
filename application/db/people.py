from datetime import datetime


def get_employees():
    print(f"Список сотрудников получен. Дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}")