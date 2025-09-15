"""
Основная логика расчета арбитражных маршрутов
"""
from typing import List, Dict, Tuple
import itertools
from ..models.data_models import (
    ArbitrageRoute, ExchangeStep, CalculationSettings,
    Currency, ExchangeType, ExchangeRate, Commission
)


class ArbitrageCalculator:
    """Калькулятор арбитражных маршрутов"""
    
    def __init__(self, settings: CalculationSettings):
        self.settings = settings
        self.exchange_rates = settings.exchange_rates
        self.commissions = settings.commissions
    
    def calculate_all_routes(self) -> List[ArbitrageRoute]:
        """Рассчитывает все возможные арбитражные маршруты"""
        routes = []
        
        # Простые двухшаговые маршруты для начала
        simple_routes = [
            # RUB → USD → AMD
            (ExchangeType.RU_CARD, ExchangeType.BYBIT_P2P, ExchangeType.AM_CARD),
            # AMD → USD → RUB  
            (ExchangeType.AM_CARD, ExchangeType.BYBIT_P2P, ExchangeType.RU_CARD),
            # RUB → USD → RUB (через обменник)
            (ExchangeType.RU_CARD, ExchangeType.BYBIT_P2P, ExchangeType.EXCHANGER),
            # AMD → USD → AMD (через обменник) 
            (ExchangeType.AM_CARD, ExchangeType.BYBIT_P2P, ExchangeType.EXCHANGER),
            # RUB → AMD (через обменник)
            (ExchangeType.RU_CARD, ExchangeType.EXCHANGER),
            # AMD → RUB (через обменник)
            (ExchangeType.AM_CARD, ExchangeType.EXCHANGER),
        ]
        
        for platform_sequence in simple_routes:
            try:
                route = self._calculate_route(platform_sequence)
                if route and route.profit_loss_percent > -50:  # Исключаем нереальные убытки
                    routes.append(route)
            except Exception as e:
                print(f"Ошибка при расчете маршрута {platform_sequence}: {e}")
                continue
        
        # Сортируем по выгоде (по убыванию)
        routes.sort(key=lambda x: x.profit_loss_percent, reverse=True)
        return routes
    
    def _calculate_route(self, platform_sequence: Tuple[ExchangeType, ...]) -> ArbitrageRoute:
        """Рассчитывает конкретный маршрут"""
        steps = []
        current_amount = self.settings.start_amount
        current_currency = self.settings.start_currency
        total_commission = 0.0
        
        for i in range(len(platform_sequence) - 1):
            from_platform = platform_sequence[i]
            to_platform = platform_sequence[i + 1]
            
            # Определяем валюту перехода
            target_currency = self._get_platform_currency(to_platform, current_currency)
            
            # Находим курс обмена
            exchange_rate = self._find_exchange_rate(
                current_currency, target_currency, from_platform
            )
            
            if not exchange_rate:
                return None  # Невозможный маршрут
            
            # Рассчитываем комиссию
            commission = self._calculate_commission(
                current_currency, target_currency, from_platform, current_amount
            )
            
            # Применяем обмен
            amount_after_commission = current_amount - commission
            amount_after_exchange = amount_after_commission * exchange_rate.sell_rate
            
            step = ExchangeStep(
                from_platform=from_platform,
                to_platform=to_platform,
                from_currency=current_currency,
                to_currency=target_currency,
                amount_before=current_amount,
                amount_after=amount_after_exchange,
                exchange_rate=exchange_rate.sell_rate,
                commission=commission,
                description=f"{from_platform.value} → {to_platform.value}: "
                           f"{current_amount:.2f} {current_currency.value} → "
                           f"{amount_after_exchange:.2f} {target_currency.value}"
            )
            
            steps.append(step)
            current_amount = amount_after_exchange
            current_currency = target_currency
            total_commission += commission
        
        # Рассчитываем прибыль/убыток
        profit_loss = current_amount - self.settings.start_amount
        profit_loss_percent = (profit_loss / self.settings.start_amount) * 100
        
        return ArbitrageRoute(
            steps=steps,
            start_currency=self.settings.start_currency,
            start_amount=self.settings.start_amount,
            final_currency=current_currency,
            final_amount=current_amount,
            profit_loss=profit_loss,
            profit_loss_percent=profit_loss_percent,
            total_commission=total_commission
        )
    
    def _get_platform_currency(self, platform: ExchangeType, current_currency: Currency) -> Currency:
        """Определяет валюту для платформы"""
        platform_currencies = {
            ExchangeType.RU_CARD: Currency.RUB,
            ExchangeType.AM_CARD: Currency.AMD,
            ExchangeType.BYBIT_P2P: Currency.USD,
            ExchangeType.EXCHANGER: Currency.USD  # Может быть любая
        }
        
        if platform == ExchangeType.EXCHANGER:
            # Для обменника выбираем наиболее логичную валюту
            if current_currency == Currency.RUB:
                return Currency.USD
            elif current_currency == Currency.AMD:
                return Currency.USD
            else:
                return Currency.RUB
        
        return platform_currencies.get(platform, current_currency)
    
    def _find_exchange_rate(self, from_currency: Currency, to_currency: Currency, 
                           platform: ExchangeType) -> ExchangeRate:
        """Находит курс обмена для валютной пары"""
        # Пробуем найти прямой курс
        for key, rate in self.exchange_rates.items():
            if (rate.from_currency == from_currency and 
                rate.to_currency == to_currency and 
                rate.platform == platform):
                return rate
        
        # Пробуем найти обратный курс
        for key, rate in self.exchange_rates.items():
            if (rate.from_currency == to_currency and 
                rate.to_currency == from_currency and 
                rate.platform == platform):
                # Используем обратный курс
                return ExchangeRate(
                    from_currency=from_currency,
                    to_currency=to_currency,
                    buy_rate=1.0 / rate.sell_rate if rate.sell_rate != 0 else 0,
                    sell_rate=1.0 / rate.buy_rate if rate.buy_rate != 0 else 0,
                    platform=platform
                )
        
        # Если курс не найден, возвращаем курс 1:1 для тестирования
        return ExchangeRate(
            from_currency=from_currency,
            to_currency=to_currency,
            buy_rate=1.0,
            sell_rate=1.0,
            platform=platform
        )
    
    def _calculate_commission(self, from_currency: Currency, to_currency: Currency,
                            platform: ExchangeType, amount: float) -> float:
        """Рассчитывает комиссию за операцию"""
        commission_key = f"{from_currency.value}_{to_currency.value}_{platform.value}"
        
        if commission_key in self.commissions:
            commission_info = self.commissions[commission_key]
            percentage_commission = amount * (commission_info.rate / 100)
            return percentage_commission + commission_info.fixed_amount
        
        # Комиссия по умолчанию
        default_rates = {
            ExchangeType.RU_CARD: 0.0,
            ExchangeType.AM_CARD: 0.0,
            ExchangeType.BYBIT_P2P: 0.1,
            ExchangeType.EXCHANGER: 1.0
        }
        
        return amount * (default_rates.get(platform, 0.5) / 100)
