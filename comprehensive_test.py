"""
ПОЛНАЯ ПРОВЕРКА ВСЕХ КОМПОНЕНТОВ КАЛЬКУЛЯТОРА
"""
import sys
import os
sys.path.append(os.path.dirname(__file__))

from src.models.data_models import *
from src.calculations.simple_calculator import SimpleArbitrageCalculator

def test_data_models():
    """Тест 1: Проверка моделей данных"""
    print("=" * 60)
    print("ТЕСТ 1: МОДЕЛИ ДАННЫХ")
    print("=" * 60)
    
    try:
        # Тест валют
        rub = Currency.RUB
        amd = Currency.AMD
        usd = Currency.USD
        print(f"✅ Валюты созданы: {rub}, {amd}, {usd}")
        
        # Тест типов платформ
        bybit = ExchangeType.BYBIT_P2P
        exchanger = ExchangeType.EXCHANGER
        print(f"✅ Платформы созданы: {bybit}, {exchanger}")
        
        # Тест курса обмена
        rate = ExchangeRate(Currency.USD, Currency.RUB, 95.0, 96.0, ExchangeType.BYBIT_P2P)
        print(f"✅ Курс обмена создан: {rate.from_currency} → {rate.to_currency}")
        print(f"   Покупка: {rate.buy_rate}, Продажа: {rate.sell_rate}")
        
        # Тест комиссии
        commission = Commission(ExchangeType.BYBIT_P2P, Currency.USD, Currency.RUB, 0.1)
        print(f"✅ Комиссия создана: {commission.rate}%")
        
        # Тест баланса
        balance = Balance(100000, 500000)
        print(f"✅ Баланс создан: RUB={balance.rub_amount}, AMD={balance.amd_amount}")
        
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в моделях данных: {e}")
        return False

def test_settings_creation():
    """Тест 2: Создание настроек"""
    print("\n" + "=" * 60)
    print("ТЕСТ 2: СОЗДАНИЕ НАСТРОЕК")
    print("=" * 60)
    
    try:
        # Создаем курсы как в интерфейсе
        exchange_rates = {}
        
        # USD/RUB Bybit
        exchange_rates["USD_RUB_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.RUB, 95.0, 96.0, ExchangeType.BYBIT_P2P
        )
        print(f"✅ USD/RUB Bybit: покупка {95.0}, продажа {96.0}")
        
        # USD/AMD Bybit
        exchange_rates["USD_AMD_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.AMD, 380.0, 390.0, ExchangeType.BYBIT_P2P
        )
        print(f"✅ USD/AMD Bybit: покупка {380.0}, продажа {390.0}")
        
        # RUB/AMD обменник
        exchange_rates["RUB_AMD_EXCHANGER"] = ExchangeRate(
            Currency.RUB, Currency.AMD, 4.0, 4.0, ExchangeType.EXCHANGER
        )
        print(f"✅ RUB/AMD Обменник: {4.0}")
        
        # USD/RUB обменник
        exchange_rates["USD_RUB_EXCHANGER"] = ExchangeRate(
            Currency.USD, Currency.RUB, 95.8, 95.8, ExchangeType.EXCHANGER
        )
        print(f"✅ USD/RUB Обменник: {95.8}")
        
        print(f"✅ Всего курсов создано: {len(exchange_rates)}")
        
        # Комиссии
        commissions = {}
        for platform in ["BYBIT", "EXCHANGER", "RU_CARD", "AM_CARD"]:
            rate = 0.1 if platform == "BYBIT" else (1.0 if platform == "EXCHANGER" else 0.0)
            for from_curr in Currency:
                for to_curr in Currency:
                    if from_curr != to_curr:
                        key = f"{from_curr.value}_{to_curr.value}_{platform}"
                        exchange_type = getattr(ExchangeType, platform) if hasattr(ExchangeType, platform) else ExchangeType.EXCHANGER
                        commissions[key] = Commission(exchange_type, from_curr, to_curr, rate)
        
        print(f"✅ Комиссий создано: {len(commissions)}")
        
        # Настройки
        settings = CalculationSettings(
            exchange_rates=exchange_rates,
            commissions=commissions,
            balance=Balance(100000, 500000),
            start_currency=Currency.RUB,
            start_amount=10000
        )
        
        print(f"✅ Настройки созданы: {settings.start_currency}, сумма {settings.start_amount}")
        print(f"   Курсов в настройках: {len(settings.exchange_rates)}")
        print(f"   Комиссий в настройках: {len(settings.commissions)}")
        
        return settings
        
    except Exception as e:
        print(f"❌ Ошибка создания настроек: {e}")
        return None

def test_calculator_initialization(settings):
    """Тест 3: Инициализация калькулятора"""
    print("\n" + "=" * 60)
    print("ТЕСТ 3: ИНИЦИАЛИЗАЦИЯ КАЛЬКУЛЯТОРА")
    print("=" * 60)
    
    try:
        calc = SimpleArbitrageCalculator(settings)
        print(f"✅ Калькулятор создан")
        print(f"   Курсов в калькуляторе: {len(calc.rates)}")
        print(f"   Комиссий в калькуляторе: {len(calc.commissions)}")
        print(f"   Начальная валюта: {calc.settings.start_currency}")
        print(f"   Начальная сумма: {calc.settings.start_amount}")
        
        # Проверяем доступные курсы
        print("\n📊 Доступные курсы:")
        for key, rate in calc.rates.items():
            print(f"   {key}: {rate.from_currency.value} → {rate.to_currency.value}")
            print(f"      Покупка: {rate.buy_rate}, Продажа: {rate.sell_rate}, Платформа: {rate.platform.value}")
        
        return calc
        
    except Exception as e:
        print(f"❌ Ошибка инициализации калькулятора: {e}")
        return None

def test_manual_calculations():
    """Тест 4: Ручные расчеты для проверки"""
    print("\n" + "=" * 60)
    print("ТЕСТ 4: РУЧНЫЕ РАСЧЕТЫ")
    print("=" * 60)
    
    start_amount = 10000  # RUB
    
    print(f"Начальная сумма: {start_amount} RUB")
    
    # Вариант 1: RUB → AMD через обменник (прямо)
    print("\n🔄 Вариант 1: RUB → AMD (прямой обмен)")
    rate_rub_amd = 4.0  # за 1 рубль получаем 4 драма
    commission_rate = 1.0  # 1% комиссия
    
    commission = start_amount * (commission_rate / 100)
    amount_after_commission = start_amount - commission
    final_amd = amount_after_commission * rate_rub_amd
    
    print(f"   Курс: 1 RUB = {rate_rub_amd} AMD")
    print(f"   Комиссия {commission_rate}%: {commission} RUB")
    print(f"   После комиссии: {amount_after_commission} RUB")
    print(f"   Итоговая сумма: {final_amd} AMD")
    
    # Переводим обратно в рубли для сравнения
    equivalent_rub = final_amd / rate_rub_amd
    profit_loss = equivalent_rub - start_amount
    profit_percent = (profit_loss / start_amount) * 100
    
    print(f"   Эквивалент в RUB: {equivalent_rub}")
    print(f"   Прибыль/убыток: {profit_loss} RUB ({profit_percent:.2f}%)")
    
    # Вариант 2: RUB → USD → AMD через Bybit
    print("\n🔄 Вариант 2: RUB → USD → AMD (через Bybit)")
    
    # Шаг 1: RUB → USD
    usd_rub_rate = 96.0  # продаем доллары за рубли (обратная операция - покупаем доллары)
    rub_to_usd_rate = 1.0 / usd_rub_rate
    
    commission1 = start_amount * 0.001  # 0.1%
    amount_after_comm1 = start_amount - commission1
    usd_amount = amount_after_comm1 * rub_to_usd_rate
    
    print(f"   Шаг 1: RUB → USD")
    print(f"   Курс: 1 USD = {usd_rub_rate} RUB, значит 1 RUB = {rub_to_usd_rate:.6f} USD")
    print(f"   Комиссия: {commission1} RUB")
    print(f"   Получили USD: {usd_amount:.4f}")
    
    # Шаг 2: USD → AMD
    usd_amd_rate = 390.0  # продаем доллары за драмы
    
    commission2 = usd_amount * 0.001  # 0.1%
    amount_after_comm2 = usd_amount - commission2
    final_amd_2 = amount_after_comm2 * usd_amd_rate
    
    print(f"   Шаг 2: USD → AMD")
    print(f"   Курс: 1 USD = {usd_amd_rate} AMD")
    print(f"   Комиссия: {commission2:.6f} USD")
    print(f"   Итоговая сумма: {final_amd_2:.2f} AMD")
    
    # Эквивалент в рублях
    equivalent_rub_2 = (final_amd_2 / usd_amd_rate) * usd_rub_rate
    profit_loss_2 = equivalent_rub_2 - start_amount
    profit_percent_2 = (profit_loss_2 / start_amount) * 100
    
    print(f"   Эквивалент в RUB: {equivalent_rub_2:.2f}")
    print(f"   Прибыль/убыток: {profit_loss_2:.2f} RUB ({profit_percent_2:.2f}%)")
    
    return [
        (equivalent_rub, profit_percent),
        (equivalent_rub_2, profit_percent_2)
    ]

def test_calculator_results(calc, manual_results):
    """Тест 5: Сравнение результатов калькулятора с ручными расчетами"""
    print("\n" + "=" * 60)
    print("ТЕСТ 5: РЕЗУЛЬТАТЫ КАЛЬКУЛЯТОРА")
    print("=" * 60)
    
    try:
        routes = calc.calculate_routes()
        print(f"✅ Калькулятор завершил работу")
        print(f"   Найдено маршрутов: {len(routes)}")
        
        if not routes:
            print("❌ Нет маршрутов!")
            return False
        
        print("\n📈 Результаты калькулятора:")
        for i, route in enumerate(routes):
            print(f"   Маршрут {i+1}: {route.start_currency.value} → {route.final_currency.value}")
            print(f"      Начальная сумма: {route.start_amount}")
            print(f"      Итоговая сумма: {route.final_amount:.2f}")
            print(f"      Прибыль/убыток: {route.profit_loss:.2f} ({route.profit_loss_percent:.2f}%)")
            print(f"      Комиссия: {route.total_commission:.2f}")
            print()
        
        # Сравнение с ручными расчетами
        print("🔍 СРАВНЕНИЕ С РУЧНЫМИ РАСЧЕТАМИ:")
        print(f"   Ручной расчет 1 (прямой): {manual_results[0][1]:.2f}%")
        print(f"   Ручной расчет 2 (через USD): {manual_results[1][1]:.2f}%")
        
        if len(routes) >= 2:
            calc_percent_1 = routes[0].profit_loss_percent
            calc_percent_2 = routes[1].profit_loss_percent
            
            print(f"   Калькулятор 1: {calc_percent_1:.2f}%")
            print(f"   Калькулятор 2: {calc_percent_2:.2f}%")
            
            # Проверяем соответствие (допускаем погрешность 0.1%)
            diff1 = abs(manual_results[0][1] - calc_percent_1)
            diff2 = abs(manual_results[1][1] - calc_percent_2)
            
            if diff1 < 0.1 and diff2 < 0.1:
                print("✅ РЕЗУЛЬТАТЫ СОВПАДАЮТ!")
                return True
            else:
                print(f"❌ РЕЗУЛЬТАТЫ НЕ СОВПАДАЮТ! Разница: {diff1:.3f}%, {diff2:.3f}%")
                return False
        else:
            print("❌ Недостаточно маршрутов для сравнения")
            return False
        
    except Exception as e:
        print(f"❌ Ошибка в калькуляторе: {e}")
        return False

def test_different_inputs():
    """Тест 6: Разные входные данные"""
    print("\n" + "=" * 60)
    print("ТЕСТ 6: РАЗНЫЕ ВХОДНЫЕ ДАННЫЕ")
    print("=" * 60)
    
    test_cases = [
        (Currency.RUB, 5000),
        (Currency.RUB, 50000),
        (Currency.AMD, 40000),
        (Currency.AMD, 400000),
    ]
    
    try:
        for currency, amount in test_cases:
            print(f"\n🧪 Тест: {currency.value}, сумма {amount}")
            
            # Создаем настройки
            exchange_rates = {
                "USD_RUB_BYBIT_P2P": ExchangeRate(Currency.USD, Currency.RUB, 95.0, 96.0, ExchangeType.BYBIT_P2P),
                "USD_AMD_BYBIT_P2P": ExchangeRate(Currency.USD, Currency.AMD, 380.0, 390.0, ExchangeType.BYBIT_P2P),
                "RUB_AMD_EXCHANGER": ExchangeRate(Currency.RUB, Currency.AMD, 4.0, 4.0, ExchangeType.EXCHANGER),
                "USD_RUB_EXCHANGER": ExchangeRate(Currency.USD, Currency.RUB, 95.8, 95.8, ExchangeType.EXCHANGER),
            }
            
            commissions = {}
            settings = CalculationSettings(
                exchange_rates=exchange_rates,
                commissions=commissions,
                balance=Balance(100000, 500000),
                start_currency=currency,
                start_amount=amount
            )
            
            calc = SimpleArbitrageCalculator(settings)
            routes = calc.calculate_routes()
            
            if routes:
                best_route = routes[0]
                print(f"   ✅ Лучший маршрут: {best_route.profit_loss_percent:.2f}%")
                print(f"      Итоговая сумма: {best_route.final_amount:.2f} {best_route.final_currency.value}")
            else:
                print(f"   ❌ Нет маршрутов")
                
        return True
        
    except Exception as e:
        print(f"❌ Ошибка в тестах разных данных: {e}")
        return False

def main():
    """Основная функция тестирования"""
    print("🔍 ЗАПУСК ПОЛНОЙ ПРОВЕРКИ АРБИТРАЖНОГО КАЛЬКУЛЯТОРА")
    
    all_tests_passed = True
    
    # Тест 1: Модели данных
    if not test_data_models():
        all_tests_passed = False
    
    # Тест 2: Создание настроек
    settings = test_settings_creation()
    if not settings:
        all_tests_passed = False
        return
    
    # Тест 3: Инициализация калькулятора
    calc = test_calculator_initialization(settings)
    if not calc:
        all_tests_passed = False
        return
    
    # Тест 4: Ручные расчеты
    manual_results = test_manual_calculations()
    
    # Тест 5: Сравнение результатов
    if not test_calculator_results(calc, manual_results):
        all_tests_passed = False
    
    # Тест 6: Разные входные данные
    if not test_different_inputs():
        all_tests_passed = False
    
    # Итоговый результат
    print("\n" + "=" * 60)
    print("ИТОГОВЫЙ РЕЗУЛЬТАТ")
    print("=" * 60)
    
    if all_tests_passed:
        print("🎉 ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
        print("✅ Калькулятор работает корректно")
        print("✅ Можно создавать финальную версию интерфейса")
    else:
        print("❌ ЕСТЬ ОШИБКИ!")
        print("🔧 Необходимо исправить найденные проблемы")
    
    input("\nНажмите Enter для завершения...")

if __name__ == "__main__":
    main()
