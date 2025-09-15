"""
Тест исправленного калькулятора
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

from src.models.data_models import *
from src.calculations.fixed_calculator import FixedArbitrageCalculator

def test_fixed_calculator():
    """Тест исправленного калькулятора"""
    
    print("=" * 60)
    print("ТЕСТ ИСПРАВЛЕННОГО КАЛЬКУЛЯТОРА")
    print("=" * 60)
    
    # Создаем настройки
    exchange_rates = {
        "USD_RUB_BYBIT_P2P": ExchangeRate(Currency.USD, Currency.RUB, 95.0, 96.0, ExchangeType.BYBIT_P2P),
        "USD_AMD_BYBIT_P2P": ExchangeRate(Currency.USD, Currency.AMD, 380.0, 390.0, ExchangeType.BYBIT_P2P),
        "RUB_AMD_EXCHANGER": ExchangeRate(Currency.RUB, Currency.AMD, 4.0, 4.0, ExchangeType.EXCHANGER),
        "USD_RUB_EXCHANGER": ExchangeRate(Currency.USD, Currency.RUB, 95.8, 95.8, ExchangeType.EXCHANGER),
    }
    
    settings = CalculationSettings(
        exchange_rates=exchange_rates,
        commissions={},
        balance=Balance(100000, 500000),
        start_currency=Currency.RUB,
        start_amount=10000
    )
    
    # Тестируем калькулятор
    calc = FixedArbitrageCalculator(settings)
    routes = calc.calculate_routes()
    
    print("\n" + "=" * 60)
    print("РЕЗУЛЬТАТЫ")
    print("=" * 60)
    
    if routes:
        for i, route in enumerate(routes):
            print(f"\nМаршрут {i+1}: {route.start_currency.value} → {route.final_currency.value}")
            print(f"  Начальная сумма: {route.start_amount}")
            print(f"  Итоговая сумма: {route.final_amount:.2f}")
            print(f"  Прибыль/убыток: {route.profit_loss:.2f} ({route.profit_loss_percent:.2f}%)")
            print(f"  Комиссия: {route.total_commission:.2f}")
        
        # Проверяем правильность сортировки
        print("\n🔍 ПРОВЕРКА СОРТИРОВКИ:")
        print(f"Лучший маршрут: {routes[0].profit_loss_percent:.2f}%")
        print(f"Худший маршрут: {routes[-1].profit_loss_percent:.2f}%")
        
        if routes[0].profit_loss_percent >= routes[-1].profit_loss_percent:
            print("✅ Сортировка правильная!")
        else:
            print("❌ Сортировка неправильная!")
        
        # Проверяем ожидаемые результаты
        print("\n🎯 ПРОВЕРКА ОЖИДАЕМЫХ РЕЗУЛЬТАТОВ:")
        expected_results = [-0.20, -1.00]  # Ожидаемые проценты
        
        success = True
        for i, expected in enumerate(expected_results):
            if i < len(routes):
                actual = routes[i].profit_loss_percent
                diff = abs(actual - expected)
                if diff < 0.01:  # Допустимая погрешность 0.01%
                    print(f"✅ Маршрут {i+1}: ожидалось {expected}%, получили {actual:.2f}%")
                else:
                    print(f"❌ Маршрут {i+1}: ожидалось {expected}%, получили {actual:.2f}% (разница {diff:.2f}%)")
                    success = False
        
        if success:
            print("\n🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ! КАЛЬКУЛЯТОР РАБОТАЕТ ПРАВИЛЬНО!")
        else:
            print("\n❌ ЕСТЬ ОШИБКИ В РАСЧЕТАХ!")
            
    else:
        print("❌ Нет маршрутов!")
    
    # Тест с разными валютами
    print("\n" + "=" * 60)
    print("ТЕСТ С AMD")
    print("=" * 60)
    
    settings.start_currency = Currency.AMD
    settings.start_amount = 40000
    
    calc2 = FixedArbitrageCalculator(settings)
    routes2 = calc2.calculate_routes()
    
    if routes2:
        print(f"\nЛучший маршрут для AMD: {routes2[0].profit_loss_percent:.2f}%")
        print(f"Итоговая сумма: {routes2[0].final_amount:.2f} {routes2[0].final_currency.value}")
    
    input("\nНажмите Enter для завершения...")

if __name__ == "__main__":
    test_fixed_calculator()
