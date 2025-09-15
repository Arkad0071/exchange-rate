"""
Тест нового калькулятора
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

from src.models.data_models import *
from src.calculations.simple_calculator import SimpleArbitrageCalculator

def test_new_calculator():
    """Тест нового упрощенного калькулятора"""
    
    print("=== ТЕСТ НОВОГО КАЛЬКУЛЯТОРА ===\n")
    
    # Создаем курсы как в интерфейсе
    exchange_rates = {}
    
    # USD/RUB Bybit
    exchange_rates["USD_RUB_BYBIT_P2P"] = ExchangeRate(
        Currency.USD, Currency.RUB, 95.0, 96.0, ExchangeType.BYBIT_P2P
    )
    
    # USD/AMD Bybit  
    exchange_rates["USD_AMD_BYBIT_P2P"] = ExchangeRate(
        Currency.USD, Currency.AMD, 380.0, 390.0, ExchangeType.BYBIT_P2P
    )
    
    # RUB/AMD обменник
    exchange_rates["RUB_AMD_EXCHANGER"] = ExchangeRate(
        Currency.RUB, Currency.AMD, 4.0, 4.0, ExchangeType.EXCHANGER
    )
    
    print("Курсы:")
    for key, rate in exchange_rates.items():
        print(f"  {rate.from_currency.value} → {rate.to_currency.value}: покупка {rate.buy_rate}, продажа {rate.sell_rate}")
    
    # Комиссии
    commissions = {}
    
    # Настройки
    settings = CalculationSettings(
        exchange_rates=exchange_rates,
        commissions=commissions,
        balance=Balance(100000, 50000),
        start_currency=Currency.RUB,
        start_amount=10000
    )
    
    # Тестируем калькулятор
    calc = SimpleArbitrageCalculator(settings)
    routes = calc.calculate_routes()
    
    print(f"\n=== РЕЗУЛЬТАТЫ ===")
    print(f"Найдено маршрутов: {len(routes)}")
    
    for i, route in enumerate(routes):
        print(f"\nМаршрут {i+1}:")
        print(f"  {route.start_currency.value} → {route.final_currency.value}")
        print(f"  Начало: {route.start_amount}")
        print(f"  Итог: {route.final_amount:.2f}")
        print(f"  Прибыль: {route.profit_loss:.2f} ({route.profit_loss_percent:.2f}%)")
    
    # Тест с другой валютой
    print(f"\n" + "="*50)
    print(f"ТЕСТ С AMD")
    
    settings.start_currency = Currency.AMD
    settings.start_amount = 40000
    
    calc2 = SimpleArbitrageCalculator(settings)
    routes2 = calc2.calculate_routes()
    
    print(f"Найдено маршрутов: {len(routes2)}")
    for i, route in enumerate(routes2):
        print(f"\nМаршрут {i+1}:")
        print(f"  {route.start_currency.value} → {route.final_currency.value}")
        print(f"  Начало: {route.start_amount}")
        print(f"  Итог: {route.final_amount:.2f}")
        print(f"  Прибыль: {route.profit_loss:.2f} ({route.profit_loss_percent:.2f}%)")

if __name__ == "__main__":
    test_new_calculator()
