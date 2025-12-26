import flet as ft
from typing import Dict, Callable

class TransactionItem(ft.UserControl):
    def __init__(self, transaction: Dict, on_delete: Callable):
        super().__init__()
        self.transaction = transaction
        self.on_delete = on_delete
        self.id = transaction.get('id')
        self.description = transaction.get('description', '')
        self.amount = transaction.get('amount', 0)
        self.type = transaction.get('type', '')
        self.category = transaction.get('category', '')
        self.created_at = transaction.get('created_at', '')
        
        # Format the date for display
        self.formatted_date = self.format_date(self.created_at)

    def format_date(self, date_string):
        """Format the date string for better display"""
        if not date_string:
            return ""
        try:
            # Try to parse ISO format date
            from datetime import datetime
            dt = datetime.fromisoformat(date_string.replace('Z', '+00:00'))
            return dt.strftime("%d/%m/%Y %H:%M")
        except:
            return date_string

    def build(self):
        # Determine color and icon based on transaction type
        if self.type == 'income':
            amount_color = ft.colors.GREEN_700
            icon = ft.icons.TRENDING_UP
            amount_prefix = "+"
        else:
            amount_color = ft.colors.RED_700
            icon = ft.icons.TRENDING_DOWN
            amount_prefix = "-"

        return ft.Card(
            content=ft.Container(
                content=ft.Column(
                    [
                        ft.ListTile(
                            leading=ft.Icon(
                                icon,
                                color=amount_color
                            ),
                            title=ft.Text(self.description, weight=ft.FontWeight.BOLD),
                            subtitle=ft.Text(f"{self.category} • {self.formatted_date}"),
                            trailing=ft.Text(
                                f"S/. {amount_prefix}{self.amount:,.2f}",
                                size=16,
                                weight=ft.FontWeight.BOLD,
                                color=amount_color
                            ),
                        ),
                        ft.Row(
                            [
                                ft.TextButton(
                                    "Eliminar",
                                    icon=ft.icons.DELETE,
                                    on_click=lambda e: self.on_delete(self.transaction),
                                )
                            ],
                            alignment=ft.MainAxisAlignment.END,
                        )
                    ]
                ),
                padding=10,
            )
        )