"""
Чистый работающий интерфейс в высоком разрешении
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
from src.calculations.simple_calculator import SimpleArbitrageCalculator


class CleanArbitrageUI:
    """Чистый рабочий интерфейс арбитражного калькулятора"""
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Арбитражный калькулятор")
        
        # Высокое разрешение
        self.root.geometry("1920x1080")
        self.root.state('zoomed')  # Максимизировать окно
        
        # Светлые цвета
        bg_color = '#f8f9fa'
        card_color = '#ffffff'
        
        self.root.configure(bg=bg_color)
        
        # Данные
        self.exchange_rates = {}
        self.commissions = {}
        self.balance = Balance()
        
        # Создаем интерфейс
        self.create_interface()
        
    def create_interface(self):
        """Создает основной интерфейс"""
        
        # Главный контейнер
        main_frame = tk.Frame(self.root, bg='#f8f9fa')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Заголовок
        title_frame = tk.Frame(main_frame, bg='#f8f9fa')
        title_frame.pack(fill=tk.X, pady=(0, 30))
        
        title_label = tk.Label(title_frame, 
                              text="Арбитражный калькулятор", 
                              font=('Arial', 28, 'bold'),
                              bg='#f8f9fa',
                              fg='#1a1a1a')
        title_label.pack(anchor=tk.W)
        
        subtitle_label = tk.Label(title_frame,
                                 text="Расчет выгоды арбитражных операций между валютами",
                                 font=('Arial', 14),
                                 bg='#f8f9fa',
                                 fg='#666666')
        subtitle_label.pack(anchor=tk.W, pady=(5, 0))
        
        # Основной контент - две колонки
        content_frame = tk.Frame(main_frame, bg='#f8f9fa')
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Левая панель - настройки
        self.create_settings_panel(content_frame)
        
        # Правая панель - результаты  
        self.create_results_panel(content_frame)
        
    def create_settings_panel(self, parent):
        """Создает панель настроек"""
        
        # Контейнер левой панели
        left_container = tk.Frame(parent, bg='#f8f9fa')
        left_container.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 20))
        left_container.pack_propagate(False)
        left_container.configure(width=700)
        
        # Белая карточка
        settings_card = tk.Frame(left_container, 
                               bg='#ffffff',
                               relief=tk.RAISED,
                               bd=1)
        settings_card.pack(fill=tk.BOTH, expand=True)
        
        # Контент карточки с отступами
        content = tk.Frame(settings_card, bg='#ffffff')
        content.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Заголовок секции
        settings_title = tk.Label(content,
                                text="Настройки",
                                font=('Arial', 20, 'bold'),
                                bg='#ffffff',
                                fg='#1a1a1a')
        settings_title.pack(anchor=tk.W, pady=(0, 30))
        
        # Создаем секции
        self.create_balance_section(content)
        self.create_currency_section(content)
        self.create_rates_section(content)
        self.create_commission_section(content)
        self.create_calculate_button(content)
        
    def create_balance_section(self, parent):
        """Секция баланса"""
        
        # Заголовок секции
        section_title = tk.Label(parent,
                               text="Начальный баланс",
                               font=('Arial', 16, 'bold'),
                               bg='#ffffff',
                               fg='#1a1a1a')
        section_title.pack(anchor=tk.W, pady=(0, 10))
        
        # RUB баланс
        rub_frame = tk.Frame(parent, bg='#ffffff')
        rub_frame.pack(fill=tk.X, pady=(0, 15))
        
        rub_label = tk.Label(rub_frame,
                           text="Российская карта (RUB):",
                           font=('Arial', 12),
                           bg='#ffffff',
                           fg='#333333')
        rub_label.pack(anchor=tk.W)
        
        self.rub_balance_var = tk.StringVar(value="100000")
        rub_entry = tk.Entry(rub_frame,
                           textvariable=self.rub_balance_var,
                           font=('Arial', 12),
                           width=25)
        rub_entry.pack(anchor=tk.W, pady=(5, 0))
        
        # AMD баланс
        amd_frame = tk.Frame(parent, bg='#ffffff')
        amd_frame.pack(fill=tk.X, pady=(0, 30))
        
        amd_label = tk.Label(amd_frame,
                           text="Армянская карта (AMD):",
                           font=('Arial', 12),
                           bg='#ffffff',
                           fg='#333333')
        amd_label.pack(anchor=tk.W)
        
        self.amd_balance_var = tk.StringVar(value="500000")
        amd_entry = tk.Entry(amd_frame,
                           textvariable=self.amd_balance_var,
                           font=('Arial', 12),
                           width=25)
        amd_entry.pack(anchor=tk.W, pady=(5, 0))
        
    def create_currency_section(self, parent):
        """Секция выбора валюты"""
        
        # Заголовок
        section_title = tk.Label(parent,
                               text="Параметры расчета",
                               font=('Arial', 16, 'bold'),
                               bg='#ffffff',
                               fg='#1a1a1a')
        section_title.pack(anchor=tk.W, pady=(0, 10))
        
        # Выбор валюты
        currency_frame = tk.Frame(parent, bg='#ffffff')
        currency_frame.pack(fill=tk.X, pady=(0, 15))
        
        currency_label = tk.Label(currency_frame,
                                text="Начальная валюта:",
                                font=('Arial', 12),
                                bg='#ffffff',
                                fg='#333333')
        currency_label.pack(anchor=tk.W)
        
        self.start_currency_var = tk.StringVar(value="RUB")
        
        radio_frame = tk.Frame(currency_frame, bg='#ffffff')
        radio_frame.pack(anchor=tk.W, pady=(5, 0))
        
        rub_radio = tk.Radiobutton(radio_frame,
                                 text="Рубли (RUB)",
                                 variable=self.start_currency_var,
                                 value="RUB",
                                 font=('Arial', 11),
                                 bg='#ffffff')
        rub_radio.pack(side=tk.LEFT, padx=(0, 30))
        
        amd_radio = tk.Radiobutton(radio_frame,
                                 text="Драмы (AMD)",
                                 variable=self.start_currency_var,
                                 value="AMD",
                                 font=('Arial', 11),
                                 bg='#ffffff')
        amd_radio.pack(side=tk.LEFT)
        
        # Сумма
        amount_frame = tk.Frame(parent, bg='#ffffff')
        amount_frame.pack(fill=tk.X, pady=(0, 30))
        
        amount_label = tk.Label(amount_frame,
                              text="Сумма для расчета:",
                              font=('Arial', 12),
                              bg='#ffffff',
                              fg='#333333')
        amount_label.pack(anchor=tk.W)
        
        self.start_amount_var = tk.StringVar(value="10000")
        amount_entry = tk.Entry(amount_frame,
                              textvariable=self.start_amount_var,
                              font=('Arial', 12),
                              width=25)
        amount_entry.pack(anchor=tk.W, pady=(5, 0))
        
    def create_rates_section(self, parent):
        """Секция курсов"""
        
        # Заголовок
        section_title = tk.Label(parent,
                               text="Курсы обмена",
                               font=('Arial', 16, 'bold'),
                               bg='#ffffff',
                               fg='#1a1a1a')
        section_title.pack(anchor=tk.W, pady=(0, 10))
        
        # Пояснение
        help_label = tk.Label(parent,
                            text="Введите актуальные курсы с бирж и обменников",
                            font=('Arial', 10),
                            bg='#ffffff',
                            fg='#666666')
        help_label.pack(anchor=tk.W, pady=(0, 15))
        
        self.rate_vars = {}
        
        # Сетка курсов
        rates_container = tk.Frame(parent, bg='#ffffff')
        rates_container.pack(fill=tk.X, pady=(0, 30))
        
        rates_data = [
            ("Покупка 1$ за рубли (Bybit P2P):", "USD_RUB_BYBIT_BUY", "95.5"),
            ("Продажа 1$ за рубли (Bybit P2P):", "USD_RUB_BYBIT_SELL", "96.0"),
            ("Покупка 1$ за драмы (Bybit P2P):", "USD_AMD_BYBIT_BUY", "385"),
            ("Продажа 1$ за драмы (Bybit P2P):", "USD_AMD_BYBIT_SELL", "387"),
            ("Покупка 1$ за рубли (Обменник):", "USD_RUB_EXCHANGER", "95.8"),
            ("Покупка драм за 1 рубль (Обменник):", "RUB_AMD_EXCHANGER", "4.03"),
        ]
        
        for i, (label_text, key, default_value) in enumerate(rates_data):
            rate_frame = tk.Frame(rates_container, bg='#ffffff')
            rate_frame.pack(fill=tk.X, pady=(0, 12))
            
            rate_label = tk.Label(rate_frame,
                                text=label_text,
                                font=('Arial', 11),
                                bg='#ffffff',
                                fg='#333333')
            rate_label.pack(anchor=tk.W)
            
            self.rate_vars[key] = tk.StringVar(value=default_value)
            rate_entry = tk.Entry(rate_frame,
                                textvariable=self.rate_vars[key],
                                font=('Arial', 11),
                                width=20)
            rate_entry.pack(anchor=tk.W, pady=(3, 0))
            
    def create_commission_section(self, parent):
        """Секция комиссий"""
        
        # Заголовок
        section_title = tk.Label(parent,
                               text="Комиссии (%)",
                               font=('Arial', 16, 'bold'),
                               bg='#ffffff',
                               fg='#1a1a1a')
        section_title.pack(anchor=tk.W, pady=(0, 10))
        
        self.commission_vars = {}
        
        # Комиссии
        comm_container = tk.Frame(parent, bg='#ffffff')
        comm_container.pack(fill=tk.X, pady=(0, 30))
        
        commissions_data = [
            ("Bybit P2P:", "BYBIT", "0.1"),
            ("Обменники:", "EXCHANGER", "1.0"),
            ("Российская карта:", "RU_CARD", "0.0"),
            ("Армянская карта:", "AM_CARD", "0.0"),
        ]
        
        for label_text, key, default_value in commissions_data:
            comm_frame = tk.Frame(comm_container, bg='#ffffff')
            comm_frame.pack(fill=tk.X, pady=(0, 10))
            
            comm_label = tk.Label(comm_frame,
                                text=label_text,
                                font=('Arial', 11),
                                bg='#ffffff',
                                fg='#333333')
            comm_label.pack(anchor=tk.W)
            
            self.commission_vars[key] = tk.StringVar(value=default_value)
            comm_entry = tk.Entry(comm_frame,
                                textvariable=self.commission_vars[key],
                                font=('Arial', 11),
                                width=15)
            comm_entry.pack(anchor=tk.W, pady=(3, 0))
            
    def create_calculate_button(self, parent):
        """Кнопка расчета"""
        
        button_frame = tk.Frame(parent, bg='#ffffff')
        button_frame.pack(fill=tk.X, pady=(20, 0))
        
        calc_button = tk.Button(button_frame,
                              text="РАССЧИТАТЬ АРБИТРАЖ",
                              command=self.calculate_arbitrage,
                              font=('Arial', 14, 'bold'),
                              bg='#2563eb',
                              fg='white',
                              relief=tk.FLAT,
                              bd=0,
                              pady=15,
                              cursor='hand2')
        calc_button.pack(fill=tk.X)
        
        # Hover эффекты
        def on_enter(e):
            calc_button.config(bg='#1d4ed8')
        def on_leave(e):
            calc_button.config(bg='#2563eb')
            
        calc_button.bind("<Enter>", on_enter)
        calc_button.bind("<Leave>", on_leave)
        
    def create_results_panel(self, parent):
        """Создает панель результатов"""
        
        # Контейнер правой панели
        right_container = tk.Frame(parent, bg='#f8f9fa')
        right_container.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Белая карточка результатов
        results_card = tk.Frame(right_container,
                              bg='#ffffff',
                              relief=tk.RAISED,
                              bd=1)
        results_card.pack(fill=tk.BOTH, expand=True)
        
        # Контент карточки
        content = tk.Frame(results_card, bg='#ffffff')
        content.pack(fill=tk.BOTH, expand=True, padx=40, pady=40)
        
        # Заголовок
        results_title = tk.Label(content,
                               text="Результаты арбитража",
                               font=('Arial', 20, 'bold'),
                               bg='#ffffff',
                               fg='#1a1a1a')
        results_title.pack(anchor=tk.W, pady=(0, 10))
        
        results_subtitle = tk.Label(content,
                                  text="Маршруты отсортированы по выгоде",
                                  font=('Arial', 12),
                                  bg='#ffffff',
                                  fg='#666666')
        results_subtitle.pack(anchor=tk.W, pady=(0, 20))
        
        # Таблица результатов
        self.create_results_table(content)
        
    def create_results_table(self, parent):
        """Создает таблицу результатов"""
        
        # Контейнер таблицы
        table_frame = tk.Frame(parent, bg='#ffffff')
        table_frame.pack(fill=tk.BOTH, expand=True)
        
        # Колонки таблицы
        columns = ("Маршрут", "Итоговая сумма", "Прибыль", "Процент", "Комиссия")
        
        self.results_tree = ttk.Treeview(table_frame,
                                        columns=columns,
                                        show='headings',
                                        height=25)
        
        # Настройка колонок
        column_widths = [350, 180, 140, 120, 140]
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
        """Выполняет расчет арбитража"""
        try:
            settings = self.collect_settings()
            calculator = SimpleArbitrageCalculator(settings)
            routes = calculator.calculate_routes()
            self.display_results(routes)
            
        except Exception as e:
            messagebox.showerror("Ошибка", f"Ошибка при расчете:\n{str(e)}")
    
    def collect_settings(self) -> CalculationSettings:
        """Собирает настройки из интерфейса"""
        
        # Баланс
        balance = Balance(
            rub_amount=float(self.rub_balance_var.get().replace(',', '')),
            amd_amount=float(self.amd_balance_var.get().replace(',', ''))
        )
        
        # Валюта и сумма
        start_currency = Currency(self.start_currency_var.get())
        start_amount = float(self.start_amount_var.get().replace(',', ''))
        
        # Курсы обмена
        exchange_rates = {}
        
        usd_rub_buy = float(self.rate_vars["USD_RUB_BYBIT_BUY"].get())
        usd_rub_sell = float(self.rate_vars["USD_RUB_BYBIT_SELL"].get())
        exchange_rates["USD_RUB_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_buy, usd_rub_sell, ExchangeType.BYBIT_P2P
        )
        
        usd_amd_buy = float(self.rate_vars["USD_AMD_BYBIT_BUY"].get())
        usd_amd_sell = float(self.rate_vars["USD_AMD_BYBIT_SELL"].get())
        exchange_rates["USD_AMD_BYBIT_P2P"] = ExchangeRate(
            Currency.USD, Currency.AMD, usd_amd_buy, usd_amd_sell, ExchangeType.BYBIT_P2P
        )
        
        usd_rub_exch = float(self.rate_vars["USD_RUB_EXCHANGER"].get())
        exchange_rates["USD_RUB_EXCHANGER"] = ExchangeRate(
            Currency.USD, Currency.RUB, usd_rub_exch, usd_rub_exch, ExchangeType.EXCHANGER
        )
        
        rub_amd_exch = float(self.rate_vars["RUB_AMD_EXCHANGER"].get())
        exchange_rates["RUB_AMD_EXCHANGER"] = ExchangeRate(
            Currency.RUB, Currency.AMD, rub_amd_exch, rub_amd_exch, ExchangeType.EXCHANGER
        )
        
        # Комиссии
        commissions = {}
        for platform in ["BYBIT", "EXCHANGER", "RU_CARD", "AM_CARD"]:
            rate = float(self.commission_vars[platform].get())
            for from_curr in Currency:
                for to_curr in Currency:
                    if from_curr != to_curr:
                        key = f"{from_curr.value}_{to_curr.value}_{platform}"
                        exchange_type = getattr(ExchangeType, platform) if hasattr(ExchangeType, platform) else ExchangeType.EXCHANGER
                        commissions[key] = Commission(exchange_type, from_curr, to_curr, rate)
        
        return CalculationSettings(
            exchange_rates=exchange_rates,
            commissions=commissions,
            balance=balance,
            start_currency=start_currency,
            start_amount=start_amount
        )
    
    def display_results(self, routes: List):
        """Отображает результаты в таблице"""
        
        # Очистка таблицы
        for item in self.results_tree.get_children():
            self.results_tree.delete(item)
        
        if not routes:
            self.results_tree.insert("", tk.END, values=(
                "Нет доступных маршрутов", "", "", "", ""
            ))
            return
            
        for i, route in enumerate(routes[:30]):
            # Описание маршрута
            route_desc = f"{route.start_currency.value} → {route.final_currency.value}"
            
            # Цвет строки
            if route.profit_loss_percent > 0:
                tag = "profit"
            elif route.profit_loss_percent < 0:
                tag = "loss"
            else:
                tag = "neutral"
            
            self.results_tree.insert("", tk.END, values=(
                route_desc,
                f"{route.final_amount:,.2f} {route.final_currency.value}",
                f"{route.profit_loss:+,.2f}",
                f"{route.profit_loss_percent:+.2f}%",
                f"{route.total_commission:.2f}"
            ), tags=(tag,))
        
        # Цвета для строк
        self.results_tree.tag_configure("profit", background='#dcfce7', foreground='#166534')
        self.results_tree.tag_configure("loss", background='#fef2f2', foreground='#dc2626')
        self.results_tree.tag_configure("neutral", background='#ffffff', foreground='#374151')
        
    def run(self):
        """Запускает приложение"""
        self.root.mainloop()


if __name__ == "__main__":
    app = CleanArbitrageUI()
    app.run()
