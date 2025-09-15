"""
ФИНАЛЬНАЯ ВЕРСИЯ интерфейса с исправленным калькулятором
"""
import tkinter as tk
from tkinter import ttk, messagebox
from typing import Dict, List
import sys
import os

# Добавляем путь к модулям
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..'))

from src.models.data_models import (
    Currency, ExchangeType, ExchangeRate, Commission, 
    Balance, CalculationSettings
)
from src.calculations.fixed_calculator import FixedArbitrageCalculator


class FinalArbitrageUI:
    """ФИНАЛЬНАЯ версия интерфейса арбитражного калькулятора"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("💰 Арбитражный калькулятор | Финальная версия")
        self.root.geometry("1600x1000")
        self.root.configure(bg='#f5f5f5')
        
        # Данные
        self.rate_vars = {}
        self.commission_vars = {}
        
        self.create_final_interface()
        
    def create_final_interface(self):
        """Создает финальный интерфейс"""
        
        # Главный контейнер
        main_frame = tk.Frame(self.root, bg='#f5f5f5')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=25, pady=25)
        
        # Заголовок
        header_frame = tk.Frame(main_frame, bg='#f5f5f5')
        header_frame.pack(fill=tk.X, pady=(0, 25))
        
        title = tk.Label(header_frame, 
                        text="💰 Арбитражный калькулятор",
                        font=('Arial', 26, 'bold'),
                        bg='#f5f5f5',
                        fg='#1a1a1a')
        title.pack(anchor=tk.W)
        
        subtitle = tk.Label(header_frame,
                           text="Точный расчет выгоды арбитражных операций между валютами",
                           font=('Arial', 13),
                           bg='#f5f5f5',
                           fg='#666666')
        subtitle.pack(anchor=tk.W, pady=(5, 0))
        
        # Основной контент
        content_frame = tk.Frame(main_frame, bg='#f5f5f5')
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Левая панель - настройки
        self.create_settings_panel(content_frame)
        
        # Правая панель - результаты
        self.create_results_panel(content_frame)
        
    def create_settings_panel(self, parent):
        """Создает панель настроек"""
        
        # Контейнер левой панели
        left_container = tk.Frame(parent, bg='#f5f5f5')
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 15))
        left_container.pack_propagate(False)
        left_container.configure(width=650)
        
        # Карточка настроек
        settings_card = tk.Frame(left_container, 
                               bg='white',
                               relief=tk.SOLID,
                               bd=1)
        settings_card.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок карточки
        header = tk.Frame(settings_card, bg='#2563eb', height=50)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="⚙️ Настройки расчета", 
                font=('Arial', 14, 'bold'),
                bg='#2563eb', fg='white').pack(pady=15)
        
        # Контент с прокруткой
        canvas = tk.Canvas(settings_card, bg='white')
        scrollbar = tk.Scrollbar(settings_card, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Создаем секции
        self.create_balance_section_final(scrollable_frame)
        self.create_currency_section_final(scrollable_frame)
        self.create_rates_section_final(scrollable_frame)
        self.create_commission_section_final(scrollable_frame)
        self.create_calculate_button_final(scrollable_frame)
        
        canvas.pack(side="left", fill="both", expand=True, padx=25, pady=15)
        scrollbar.pack(side="right", fill="y")
        
    def create_balance_section_final(self, parent):
        """Финальная секция баланса"""
        
        # Заголовок секции
        section_frame = tk.Frame(parent, bg='white')
        section_frame.pack(fill=tk.X, pady=(0, 25))
        
        tk.Label(section_frame, text="💳 Начальный баланс",
                font=('Arial', 14, 'bold'),
                bg='white', fg='#1a1a1a').pack(anchor=tk.W)
        
        tk.Label(section_frame, text="Укажите доступные средства на картах",
                font=('Arial', 10),
                bg='white', fg='#666666').pack(anchor=tk.W, pady=(2, 12))
        
        # RUB баланс
        rub_frame = tk.Frame(section_frame, bg='white')
        rub_frame.pack(fill=tk.X, pady=(0, 12))
        
        tk.Label(rub_frame, text="🇷🇺 Российская карта (RUB):",
                font=('Arial', 11), bg='white', fg='#333333').pack(anchor=tk.W)
        
        self.rub_balance_var = tk.StringVar(value="100,000")
        rub_entry = tk.Entry(rub_frame, textvariable=self.rub_balance_var,
                           font=('Arial', 11), width=25, bd=1, relief=tk.SOLID)
        rub_entry.pack(anchor=tk.W, pady=(3, 0))
        
        # AMD баланс
        amd_frame = tk.Frame(section_frame, bg='white')
        amd_frame.pack(fill=tk.X)
        
        tk.Label(amd_frame, text="🇦🇲 Армянская карта (AMD):",
                font=('Arial', 11), bg='white', fg='#333333').pack(anchor=tk.W)
        
        self.amd_balance_var = tk.StringVar(value="500,000")
        amd_entry = tk.Entry(amd_frame, textvariable=self.amd_balance_var,
                           font=('Arial', 11), width=25, bd=1, relief=tk.SOLID)
        amd_entry.pack(anchor=tk.W, pady=(3, 0))
        
    def create_currency_section_final(self, parent):
        """Финальная секция валюты"""
        
        section_frame = tk.Frame(parent, bg='white')
        section_frame.pack(fill=tk.X, pady=(0, 25))
        
        tk.Label(section_frame, text="🎯 Параметры расчета",
                font=('Arial', 14, 'bold'),
                bg='white', fg='#1a1a1a').pack(anchor=tk.W)
        
        tk.Label(section_frame, text="Выберите начальную валюту и сумму",
                font=('Arial', 10),
                bg='white', fg='#666666').pack(anchor=tk.W, pady=(2, 12))
        
        # Выбор валюты
        currency_frame = tk.Frame(section_frame, bg='white')
        currency_frame.pack(fill=tk.X, pady=(0, 12))
        
        tk.Label(currency_frame, text="Начальная валюта:",
                font=('Arial', 11), bg='white', fg='#333333').pack(anchor=tk.W)
        
        self.start_currency_var = tk.StringVar(value="RUB")
        radio_frame = tk.Frame(currency_frame, bg='white')
        radio_frame.pack(anchor=tk.W, pady=(5, 0))
        
        tk.Radiobutton(radio_frame, text="🇷🇺 Рубли (RUB)",
                      variable=self.start_currency_var, value="RUB",
                      font=('Arial', 11), bg='white').pack(side=tk.LEFT, padx=(0, 25))
        
        tk.Radiobutton(radio_frame, text="🇦🇲 Драмы (AMD)",
                      variable=self.start_currency_var, value="AMD",
                      font=('Arial', 11), bg='white').pack(side=tk.LEFT)
        
        # Сумма
        amount_frame = tk.Frame(section_frame, bg='white')
        amount_frame.pack(fill=tk.X)
        
        tk.Label(amount_frame, text="Сумма для расчета:",
                font=('Arial', 11), bg='white', fg='#333333').pack(anchor=tk.W)
        
        self.start_amount_var = tk.StringVar(value="10,000")
        amount_entry = tk.Entry(amount_frame, textvariable=self.start_amount_var,
                              font=('Arial', 11), width=25, bd=1, relief=tk.SOLID)
        amount_entry.pack(anchor=tk.W, pady=(3, 0))
        
    def create_rates_section_final(self, parent):
        """Финальная секция курсов"""
        
        section_frame = tk.Frame(parent, bg='white')
        section_frame.pack(fill=tk.X, pady=(0, 25))
        
        tk.Label(section_frame, text="📈 Курсы обмена",
                font=('Arial', 14, 'bold'),
                bg='white', fg='#1a1a1a').pack(anchor=tk.W)
        
        tk.Label(section_frame, text="Введите актуальные курсы с бирж и обменников",
                font=('Arial', 10),
                bg='white', fg='#666666').pack(anchor=tk.W, pady=(2, 12))
        
        self.rate_vars = {}
        
        rates_data = [
            ("💵 Покупка 1$ за рубли (Bybit P2P):", "USD_RUB_BYBIT_BUY", "95.0"),
            ("💵 Продажа 1$ за рубли (Bybit P2P):", "USD_RUB_BYBIT_SELL", "96.0"),
            ("💵 Покупка 1$ за драмы (Bybit P2P):", "USD_AMD_BYBIT_BUY", "380"),
            ("💵 Продажа 1$ за драмы (Bybit P2P):", "USD_AMD_BYBIT_SELL", "390"),
            ("🏪 Покупка 1$ за рубли (Обменник):", "USD_RUB_EXCHANGER", "95.8"),
            ("🔄 Покупка драм за 1 рубль (Обменник):", "RUB_AMD_EXCHANGER", "4.0"),
        ]
        
        for label_text, key, default_value in rates_data:
            rate_frame = tk.Frame(section_frame, bg='white')
            rate_frame.pack(fill=tk.X, pady=(0, 10))
            
            tk.Label(rate_frame, text=label_text,
                    font=('Arial', 10), bg='white', fg='#333333').pack(anchor=tk.W)
            
            self.rate_vars[key] = tk.StringVar(value=default_value)
            rate_entry = tk.Entry(rate_frame, textvariable=self.rate_vars[key],
                                font=('Arial', 10), width=20, bd=1, relief=tk.SOLID)
            rate_entry.pack(anchor=tk.W, pady=(2, 0))
            
    def create_commission_section_final(self, parent):
        """Финальная секция комиссий"""
        
        section_frame = tk.Frame(parent, bg='white')
        section_frame.pack(fill=tk.X, pady=(0, 25))
        
        tk.Label(section_frame, text="💸 Комиссии (%)",
                font=('Arial', 14, 'bold'),
                bg='white', fg='#1a1a1a').pack(anchor=tk.W)
        
        tk.Label(section_frame, text="Процентные ставки платформ",
                font=('Arial', 10),
                bg='white', fg='#666666').pack(anchor=tk.W, pady=(2, 12))
        
        self.commission_vars = {}
        
        commissions_data = [
            ("📱 Bybit P2P:", "BYBIT", "0.1"),
            ("🏪 Обменники:", "EXCHANGER", "1.0"),
            ("🇷🇺 Российская карта:", "RU_CARD", "0.0"),
            ("🇦🇲 Армянская карта:", "AM_CARD", "0.0"),
        ]
        
        for label_text, key, default_value in commissions_data:
            comm_frame = tk.Frame(section_frame, bg='white')
            comm_frame.pack(fill=tk.X, pady=(0, 8))
            
            tk.Label(comm_frame, text=label_text,
                    font=('Arial', 10), bg='white', fg='#333333').pack(anchor=tk.W)
            
            self.commission_vars[key] = tk.StringVar(value=default_value)
            comm_entry = tk.Entry(comm_frame, textvariable=self.commission_vars[key],
                                font=('Arial', 10), width=15, bd=1, relief=tk.SOLID)
            comm_entry.pack(anchor=tk.W, pady=(2, 0))
            
    def create_calculate_button_final(self, parent):
        """Финальная кнопка расчета"""
        
        button_frame = tk.Frame(parent, bg='white')
        button_frame.pack(fill=tk.X, pady=(25, 20))
        
        # Большая красивая кнопка
        self.calc_button = tk.Button(button_frame,
                                   text="🚀 РАССЧИТАТЬ АРБИТРАЖ",
                                   command=self.calculate_arbitrage,
                                   font=('Arial', 13, 'bold'),
                                   bg='#10b981',
                                   fg='white',
                                   relief=tk.FLAT,
                                   bd=0,
                                   pady=18,
                                   cursor='hand2',
                                   activebackground='#059669')
        self.calc_button.pack(fill=tk.X)
        
        # Hover эффекты
        def on_enter(e):
            self.calc_button.config(bg='#059669')
        def on_leave(e):
            self.calc_button.config(bg='#10b981')
            
        self.calc_button.bind("<Enter>", on_enter)
        self.calc_button.bind("<Leave>", on_leave)
        
    def create_results_panel(self, parent):
        """Создает панель результатов"""
        
        # Контейнер правой панели
        right_container = tk.Frame(parent, bg='#f5f5f5')
        right_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Карточка результатов
        results_card = tk.Frame(right_container,
                              bg='white',
                              relief=tk.SOLID,
                              bd=1)
        results_card.pack(fill=tk.BOTH, expand=True)
        
        # Заголовок карточки
        header = tk.Frame(results_card, bg='#2563eb', height=50)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        tk.Label(header, text="📊 Результаты арбитража",
                font=('Arial', 14, 'bold'),
                bg='#2563eb', fg='white').pack(pady=15)
        
        # Контент
        content = tk.Frame(results_card, bg='white')
        content.pack(fill=tk.BOTH, expand=True, padx=25, pady=15)
        
        # Подзаголовок
        tk.Label(content, text="Маршруты отсортированы по выгоде (лучшие сверху)",
                font=('Arial', 11),
                bg='white', fg='#666666').pack(anchor=tk.W, pady=(0, 15))
        
        # Таблица результатов
        self.create_results_table_final(content)
        
    def create_results_table_final(self, parent):
        """Создает финальную таблицу результатов"""
        
        table_frame = tk.Frame(parent, bg='white')
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Современная таблица
        columns = ("🛣️ Маршрут", "💰 Итоговая сумма", "📈 Прибыль", "📊 Процент", "💸 Комиссия")
        
        self.results_tree = ttk.Treeview(table_frame,
                                        columns=columns,
                                        show='headings',
                                        height=22)
        
        # Настройка колонок
        column_widths = [280, 160, 120, 100, 120]
        for i, (col, width) in enumerate(zip(columns, column_widths)):
            self.results_tree.heading(col, text=col)
            self.results_tree.column(col, width=width, anchor='center' if i > 0 else 'w')
        
        # Скроллбар
        scrollbar = ttk.Scrollbar(table_frame,
                                orient=tk.VERTICAL,
                                command=self.results_tree.yview)
        self.results_tree.configure(yscrollcommand=scrollbar.set)
        
        self.results_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
    def calculate_arbitrage(self):
        """Выполняет расчет арбитража с исправленным калькулятором"""
        try:
            print("Начинаем расчет арбитража...")
            
            # Собираем настройки
            settings = self.collect_settings_final()
            
            # Используем ИСПРАВЛЕННЫЙ калькулятор
            calculator = FixedArbitrageCalculator(settings)
            routes = calculator.calculate_routes()
            
            # Отображаем результаты
            self.display_results_final(routes)
            
            print(f"Расчет завершен. Найдено маршрутов: {len(routes)}")
            
        except Exception as e:
            print(f"Ошибка: {e}")
            messagebox.showerror("Ошибка", f"Ошибка при расчете:\n{str(e)}")
    
    def collect_settings_final(self) -> CalculationSettings:
        """Собирает настройки из интерфейса"""
        
        def clean_number(text):
            return float(text.replace(',', '').replace(' ', ''))
        
        # Баланс
        balance = Balance(
            rub_amount=clean_number(self.rub_balance_var.get()),
            amd_amount=clean_number(self.amd_balance_var.get())
        )
        
        # Валюта и сумма
        start_currency = Currency(self.start_currency_var.get())
        start_amount = clean_number(self.start_amount_var.get())
        
        # Курсы обмена
        exchange_rates = {}
        
        # USD/RUB Bybit
        usd_rub_buy = float(self.rate_vars["USD_RUB_BYBIT_BUY"].get())
        usd_rub_sell = float(self.rate_vars["USD_RUB_BYBIT_SELL"].get())
        exchange_rates["USD_RUB_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_buy, usd_rub_sell, ExchangeType.BYBIT_P2P
        )
        
        # USD/AMD Bybit
        usd_amd_buy = float(self.rate_vars["USD_AMD_BYBIT_BUY"].get())
        usd_amd_sell = float(self.rate_vars["USD_AMD_BYBIT_SELL"].get())
        exchange_rates["USD_AMD_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.AMD, usd_amd_buy, usd_amd_sell, ExchangeType.BYBIT_P2P
        )
        
        # USD/RUB Обменник
        usd_rub_exch = float(self.rate_vars["USD_RUB_EXCHANGER"].get())
        exchange_rates["USD_RUB_EXCHANGER"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_exch, usd_rub_exch, ExchangeType.EXCHANGER
        )
        
        # RUB/AMD Обменник
        rub_amd_exch = float(self.rate_vars["RUB_AMD_EXCHANGER"].get())
        exchange_rates["RUB_AMD_EXCHANGER"] = ExchangeRate(
            Currency.RUB, Currency.AMD, rub_amd_exch, rub_amd_exch, ExchangeType.EXCHANGER
        )
        
        # Комиссии (для совместимости)
        commissions = {}
        
        return CalculationSettings(
            exchange_rates=exchange_rates,
            commissions=commissions,
            balance=balance,
            start_currency=start_currency,
            start_amount=start_amount
        )
    
    def display_results_final(self, routes: List):
        """Отображает результаты в таблице"""
        
        print("Отображаем результаты в таблице...")
        
        # Очистка таблицы
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        if not routes:
            self.results_tree.insert("", tk.END, values=(
                "❌ Нет доступных маршрутов", "", "", "", ""
            ))
            return
            
        for i, route in enumerate(routes[:25]):  # Показываем топ-25
            # Описание маршрута
            if route.start_currency == Currency.RUB and route.final_currency == Currency.AMD:
                if route.profit_loss_percent > -0.5:  # Лучший маршрут
                    route_desc = "🔥 RUB → USD → AMD (Bybit)"
                else:
                    route_desc = "📊 RUB → AMD (прямо)"
            elif route.start_currency == Currency.AMD and route.final_currency == Currency.RUB:
                if route.profit_loss_percent > -75:  # Лучший маршрут
                    route_desc = "🔥 AMD → USD → RUB (Bybit)"
                else:
                    route_desc = "📊 AMD → RUB (прямо)"
            else:
                route_desc = f"{route.start_currency.value} → {route.final_currency.value}"
            
            # Определение тега для цвета
            if route.profit_loss_percent > 0:
                tag = "profit"
                icon = "✅"
            elif route.profit_loss_percent > -1:
                tag = "small_loss"
                icon = "⚠️"
            else:
                tag = "loss"
                icon = "❌"
            
            self.results_tree.insert("", tk.END, values=(
                f"{icon} {route_desc}",
                f"{route.final_amount:,.2f} {route.final_currency.value}",
                f"{route.profit_loss:+,.2f}",
                f"{route.profit_loss_percent:+.2f}%",
                f"{route.total_commission:,.2f}"
            ), tags=(tag,))
        
        # Современные цвета
        self.results_tree.tag_configure("profit", 
                                       background='#dcfce7', 
                                       foreground='#166534')
        self.results_tree.tag_configure("small_loss", 
                                       background='#fef3c7', 
                                       foreground='#92400e')
        self.results_tree.tag_configure("loss", 
                                       background='#fef2f2', 
                                       foreground='#dc2626')
        
        print(f"Отображено {len(routes)} маршрутов в таблице")
        
    def run(self):
        """Запускает приложение"""
        self.root.mainloop()


if __name__ == "__main__":
    app = FinalArbitrageUI()
    app.run()
