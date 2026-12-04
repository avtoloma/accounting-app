from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime


if __name__ == '__main__':
    print(f"Программа 'Бухгалтерия' запущена. Текущая дата: {datetime.now().strftime('%d.%m.%Y %H:%M')}")
    print("-" * 60)

    get_employees()
    calculate_salary()