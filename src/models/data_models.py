"""
Модели данных для арбитражного калькулятора
"""
from dataclasses import dataclass
from typing import Dict, Optional
from enum import Enum


class Currency(Enum):
    """Поддерживаемые валюты"""
    RUB = "RUB"
    AMD = "AMD" 
    USD = "USD"


class ExchangeType(Enum):
    """Типы обменных платформ"""
    RU_CARD = "RU_CARD"      # Российская карта
    AM_CARD = "AM_CARD"      # Армянская карта
    BYBIT_P2P = "BYBIT_P2P"  # Bybit P2P
    EXCHANGER = "EXCHANGER"   # Обменник


@dataclass
class ExchangeRate:
    """Курс обмена валют"""
    from_currency: Currency
    to_currency: Currency
    buy_rate: float      # Курс покупки
    sell_rate: float     # Курс продажи
    platform: ExchangeType


@dataclass
class Commission:
    """Комиссия за операцию"""
    platform: ExchangeType
    currency_from: Currency
    currency_to: Currency
    rate: float          # Комиссия в процентах (например, 1.5 для 1.5%)
    fixed_amount: float = 0.0  # Фиксированная комиссия


@dataclass
class Balance:
    """Начальный баланс пользователя"""
    rub_amount: float = 0.0  # Сумма в рублях на российской карте
    amd_amount: float = 0.0  # Сумма в драмах на армянской карте


@dataclass
class ArbitrageRoute:
    """Маршрут арбитража"""
    steps: list  # Список шагов обмена
    start_currency: Currency
    start_amount: float
    final_currency: Currency
    final_amount: float
    profit_loss: float      # Прибыль/убыток в абсолютных цифрах
    profit_loss_percent: float  # Прибыль/убыток в процентах
    total_commission: float     # Общая комиссия


@dataclass
class ExchangeStep:
    """Один шаг в маршруте обмена"""
    from_platform: ExchangeType
    to_platform: ExchangeType
    from_currency: Currency
    to_currency: Currency
    amount_before: float
    amount_after: float
    exchange_rate: float
    commission: float
    description: str


@dataclass
class CalculationSettings:
    """Настройки для расчетов"""
    exchange_rates: Dict[str, ExchangeRate]
    commissions: Dict[str, Commission]
    balance: Balance
    start_currency: Currency
    start_amount: float
