import flet as ft
from typing import Callable
import datetime

class AddTransactionForm(ft.UserControl):
    def __init__(self, on_submit: Callable):
        super().__init__()
        self.on_submit = on_submit
        
        # Form fields
        self.description_field = ft.TextField(
            label="Descripción",
            hint_text="Ej: Salario, Comida, Renta",
            width=300
        )
        
        self.amount_field = ft.TextField(
            label="Monto",
            hint_text="Ej: 150.50",
            width=300,
            keyboard_type=ft.KeyboardType.NUMBER
        )
        
        self.type_dropdown = ft.Dropdown(
            label="Tipo",
            width=300,
            options=[
                ft.dropdown.Option("income", "Ingreso"),
                ft.dropdown.Option("expense", "Gasto")
            ],
            value="expense"
        )
        
        self.category_field = ft.TextField(
            label="Categoría",
            hint_text="Ej: Alimentación, Transporte, Salario",
            width=300
        )
        
        # Date picker
        self.selected_date = ft.DatePicker(
            on_change=self.date_changed,
            first_date=datetime.date(2020, 1, 1),
            last_date=datetime.date(2030, 12, 31),
        )
        
        self.date_button = ft.ElevatedButton(
            "Seleccionar Fecha",
            icon=ft.icons.CALENDAR_TODAY,
            on_click=lambda e: self.selected_date.pick_date(),
        )
        
        self.date_display = ft.Text(
            value=datetime.date.today().strftime("%d/%m/%Y"),
            size=16
        )

    def build(self):
        return ft.Column(
            [
                self.description_field,
                self.amount_field,
                self.type_dropdown,
                self.category_field,
                ft.Row([self.date_button, self.date_display]),
            ],
            tight=True
        )
    
    def date_changed(self, e):
        self.date_display.value = self.selected_date.value.strftime("%d/%m/%Y")
        self.update()

    def _setup_date_picker(self, page):
        """Setup the date picker in the given page"""
        page.overlay.append(self.selected_date)
        
    def validate_form(self):
        """Validate form fields"""
        if not self.description_field.value:
            return "La descripción es requerida"
        if not self.amount_field.value:
            return "El monto es requerido"
        try:
            amount = float(self.amount_field.value)
            if amount <= 0:
                return "El monto debe ser mayor a 0"
        except ValueError:
            return "El monto debe ser un número válido"
        if not self.category_field.value:
            return "La categoría es requerida"
        return None

    def submit_form(self, e):
        """Submit the form data"""
        validation_error = self.validate_form()
        if validation_error:
            # For now we'll just log the error; in a real app you might show a snackbar
            print(f"Validation error: {validation_error}")
            return
            
        description = self.description_field.value
        amount = float(self.amount_field.value)
        type_ = self.type_dropdown.value
        category = self.category_field.value
        date = self.selected_date.value.strftime("%Y-%m-%d") if self.selected_date.value else None
        
        # Call the submit callback
        self.on_submit(description, amount, type_, category, date)
        
        # Reset form fields after submission
        self.description_field.value = ""
        self.amount_field.value = ""
        self.type_dropdown.value = "expense"
        self.category_field.value = ""
        self.selected_date.value = datetime.date.today()
        self.date_display.value = datetime.date.today().strftime("%d/%m/%Y")
        self.update()