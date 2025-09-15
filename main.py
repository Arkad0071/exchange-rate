"""
Точка входа в приложение арбитражного калькулятора
"""
import sys
import os

# Добавляем текущую папку в путь для импортов
sys.path.append(os.path.dirname(__file__))

from src.gui.final_ui import FinalArbitrageUI


def main():
    """Главная функция приложения"""
    print("Запуск арбитражного калькулятора...")
    
    try:
        app = FinalArbitrageUI()
        app.run()
    except Exception as e:
        print(f"Ошибка при запуске приложения: {e}")
        input("Нажмите Enter для выхода...")


if __name__ == "__main__":
    main()
