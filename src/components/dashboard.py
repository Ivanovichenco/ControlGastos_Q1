import flet as ft
from typing import Dict

class Dashboard(ft.UserControl):
    def __init__(self):
        super().__init__()
        # Initialize with default values
        self.total_income = 0
        self.total_expenses = 0
        self.balance = 0
        
        # Create the dashboard UI elements
        self.income_card = ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.ListTile(
                            leading=ft.Icon(ft.icons.TRENDING_UP, color=ft.colors.GREEN_700),
                            title=ft.Text("Ingresos", size=16, weight=ft.FontWeight.BOLD),
                            subtitle=ft.Text(f"S/. {self.total_income:,.2f}", size=20, weight=ft.FontWeight.BOLD),
                        )
                    ]
                ),
                padding=15,
            )
        )
        
        self.expenses_card = ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.ListTile(
                            leading=ft.Icon(ft.icons.TRENDING_DOWN, color=ft.colors.RED_700),
                            title=ft.Text("Gastos", size=16, weight=ft.FontWeight.BOLD),
                            subtitle=ft.Text(f"S/. {self.total_expenses:,.2f}", size=20, weight=ft.FontWeight.BOLD),
                        )
                    ]
                ),
                padding=15,
            )
        )
        
        self.balance_card = ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.ListTile(
                            leading=ft.Icon(ft.icons.ACCOUNT_BALANCE_WALLET, color=ft.colors.BLUE_700),
                            title=ft.Text("Balance", size=16, weight=ft.FontWeight.BOLD),
                            subtitle=ft.Text(f"S/. {self.balance:,.2f}", size=20, weight=ft.FontWeight.BOLD),
                        )
                    ]
                ),
                padding=15,
            )
        )

    def build(self):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Text("Resumen", size=20, weight=ft.FontWeight.BOLD),
                    ft.Row(
                        [
                            ft.Container(self.income_card, expand=1),
                            ft.Container(self.expenses_card, expand=1),
                            ft.Container(self.balance_card, expand=1),
                        ],
                        spacing=10
                    )
                ]
            ),
            padding=ft.Padding(10, 10, 10, 0)
        )

    def update_summary(self, total_income: float, total_expenses: float, balance: float):
        """Update the dashboard values"""
        self.total_income = total_income
        self.total_expenses = total_expenses
        self.balance = balance
        
        # Update the text displays
        self.income_card.content.content.controls[0].subtitle.value = f"S/. {total_income:,.2f}"
        self.expenses_card.content.content.controls[0].subtitle.value = f"S/. {total_expenses:,.2f}"
        
        # Set color based on balance
        balance_color = ft.colors.GREEN_700 if balance >= 0 else ft.colors.RED_700
        self.balance_card.content.content.controls[0].subtitle.value = f"S/. {balance:,.2f}"
        self.balance_card.content.content.controls[0].leading = ft.Icon(
            ft.icons.ACCOUNT_BALANCE_WALLET, 
            color=balance_color
        )
        
        # Update the UI
        self.update()