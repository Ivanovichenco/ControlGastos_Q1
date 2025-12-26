import flet as ft
import os
from dotenv import load_dotenv
from src.utils.database import init_supabase, get_transactions, add_transaction, delete_transaction
from src.components.add_transaction_form import AddTransactionForm
from src.components.transaction_item import TransactionItem
from src.components.dashboard import Dashboard
import asyncio
import sys
import datetime
import logging

# Configure logging
log_file_path = os.path.join(os.path.dirname(__file__), "flet_app.log")
logging.basicConfig(filename=log_file_path, level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s')
logging.info(f"Application started. Logging to {log_file_path}")


async def main(page: ft.Page):
    # Load environment variables
    load_dotenv()

    # Initialize Supabase client
    supabase_url = os.getenv("SUPABASE_URL")
    supabase_key = os.getenv("SUPABASE_KEY")

    if not supabase_url or not supabase_key:
        logging.error("Error: Supabase credentials not found in .env file.")
        page.add(ft.Text("Error: Supabase credentials no encontradas. Asegúrate de configurar .env"))
        page.update()
        return

    init_supabase(supabase_url, supabase_key)
    logging.info("Supabase client initialized in main.py")

    page.title = "Control de Ingresos y Gastos"
    page.vertical_alignment = ft.CrossAxisAlignment.START
    page.window.width = 800
    page.window.height = 600
    page.window.resizable = True

    # Define light and dark themes
    light_theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=ft.colors.TEAL,
            primary_container=ft.colors.TEAL_700,
            secondary=ft.colors.AMBER,
            secondary_container=ft.colors.AMBER_700,

            surface=ft.colors.WHITE,

            on_surface=ft.colors.BLACK,
            on_primary=ft.colors.WHITE,
            on_secondary=ft.colors.BLACK,
            error=ft.colors.RED_500,
            on_error=ft.colors.WHITE,
        )
    )

    dark_theme = ft.Theme(
        color_scheme=ft.ColorScheme(
            primary=ft.colors.GREEN_800,
            primary_container=ft.colors.GREEN_900,
            secondary=ft.colors.CYAN_700,
            secondary_container=ft.colors.CYAN_800,

            surface=ft.colors.BLUE_GREY_800,

            on_surface=ft.colors.WHITE,
            on_primary=ft.colors.WHITE,
            on_secondary=ft.colors.WHITE,
            error=ft.colors.RED_700,
            on_error=ft.colors.WHITE,
        )
    )
    
    # Set initial theme
    page.theme_mode = ft.ThemeMode.SYSTEM
    page.theme = light_theme
    page.dark_theme = dark_theme

    def theme_mode_changed(e):
        page.theme_mode = ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        page.update()

    dashboard = Dashboard()
    transactions_list_view = ft.ListView(expand=True, spacing=10)

    def update_dashboard(total_income, total_expenses, balance):
        dashboard.update_summary(total_income, total_expenses, balance)

    def load_transactions():
        transactions_list_view.controls.clear()
        transactions = get_transactions()
        
        total_income = 0
        total_expenses = 0
        
        if transactions:
            for transaction in transactions:
                transactions_list_view.controls.append(
                    TransactionItem(transaction, on_delete=on_delete_transaction)
                )
                if transaction['type'] == 'income':
                    total_income += transaction['amount']
                else:
                    total_expenses += transaction['amount']
        else:
            transactions_list_view.controls.append(ft.Text("No hay transacciones todavía."))
            
        balance = total_income - total_expenses
        update_dashboard(total_income, total_expenses, balance)
        
        page.update()

    def on_delete_transaction(transaction):
        try:
            delete_transaction(transaction['id'])
            page.snack_bar = ft.SnackBar(ft.Text("Transacción eliminada con éxito!"), open=True)
            load_transactions()
        except Exception as e:
            logging.error(f"Error al eliminar transacción: {e}")
            page.snack_bar = ft.SnackBar(ft.Text(f"Error al eliminar transacción: {e}"), open=True, bgcolor=ft.colors.RED_500)
        page.update()

    def on_new_transaction_submit(description, amount, type, category, date):
        page.dialog.open = False
        logging.info(f"Attempting to add transaction: description={description}, amount={amount}, type={type}, category={category}, date={date}")
        try:
            add_transaction(description, amount, type, category, transaction_date=date)
            logging.info("Transaction added successfully (main.py).")
            page.snack_bar = ft.SnackBar(ft.Text("Transacción registrada con éxito!"), open=True)
            load_transactions()
        except Exception as e:
            logging.error(f"Error al añadir transacción (main.py): {e}")
            page.snack_bar = ft.SnackBar(ft.Text(f"Error al registrar transacción: {e}"), open=True, bgcolor=ft.colors.RED_500)
        page.update()

    # Initialize the form and add the date picker to the page overlay
    add_transaction_form_control = AddTransactionForm(on_submit=on_new_transaction_submit)
    add_transaction_form_control._setup_date_picker(page)

    def add_dialog_open(e):
        page.dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Añadir Nueva Transacción"),
            content=add_transaction_form_control,
            actions=[
                ft.TextButton("Cancelar", on_click=lambda e: setattr(page.dialog, "open", False) or page.update()),
                ft.ElevatedButton("Guardar", on_click=lambda e: add_transaction_form_control.submit_form(e)),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.dialog.open = True
        page.update()
        logging.info("add_dialog_open function completed. Dialog should be visible.")

    page.appbar = ft.AppBar(
        title=ft.Text("Control de Ingresos y Gastos"),
        center_title=True,
        actions=[
            ft.IconButton(
                ft.icons.SUNNY,
                selected_icon=ft.icons.DARK_MODE,
                selected=page.theme_mode == ft.ThemeMode.DARK,
                on_click=theme_mode_changed,
                tooltip="Toggle theme",
            ),
        ],
    )

    page.add(
        ft.Container(
            padding=10,
            expand=True,
            content=ft.Column(
                [
                    dashboard,
                    ft.Text("Transacciones Recientes", size=20, weight=ft.FontWeight.BOLD),
                    ft.Divider(),
                    transactions_list_view,
                ],
                expand=True,
                spacing=10,
            )
        )
    )
    
    page.floating_action_button = ft.FloatingActionButton(
        icon=ft.icons.ADD,
        on_click=add_dialog_open,
        tooltip="Añadir nueva transacción",
    )
    
    # Load initial data
    load_transactions()


if __name__ == "__main__":
    ft.app(target=main)