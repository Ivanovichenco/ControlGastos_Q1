# Control de Gastos Personales

Aplicación de control de gastos personales construida con Flet y Python, con base de datos en Supabase.

## Características

- Registro de ingresos y gastos
- Visualización de resumen financiero
- Categorización de transacciones
- Interfaz intuitiva con modo claro/oscuro
- Soporte para web, escritorio (Ubuntu) y Android

## Requisitos

- Python 3.8+
- Cuenta en Supabase

## Instalación

1. Clona el repositorio:
```bash
git clone <url-del-repositorio>
cd control-gastos-personales
```

2. Crea y activa un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Ubuntu/Linux
# o
venv\Scripts\activate  # En Windows
```

3. Instala las dependencias:
```bash
pip install -r requirements.txt
```

4. Configura las variables de entorno:
```bash
cp .env.example .env
```
Luego edita el archivo `.env` con tus credenciales de Supabase.

## Configuración de Supabase

1. Crea una cuenta en [Supabase](https://supabase.com)
2. Crea un nuevo proyecto
3. Crea la tabla `transactions` con la siguiente estructura:

```sql
CREATE TABLE transactions (
  id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
  description TEXT NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  type TEXT NOT NULL CHECK (type IN ('income', 'expense')),
  category TEXT NOT NULL,
  transaction_date DATE DEFAULT CURRENT_DATE,
  created_at TIMESTAMP DEFAULT NOW()
);
```

4. Agrega tus credenciales de Supabase al archivo `.env`

## Uso

### Modo Desarrollo

```bash
python main.py
```

### Para Web

```bash
flet run main.py --web
```

### Para Desktop (Ubuntu)

```bash
flet run main.py
```

### Para Android

Para ejecutar la aplicación en Android:

1. Asegúrate de tener Android Studio instalado y el SDK configurado
2. Conecta tu dispositivo Android o inicia un emulador
3. Ejecuta:

```bash
flet run main.py --android
```

Para crear un APK instalable:

```bash
flet build android
```

### Scripts de Build

También puedes usar el script de build proporcionado:

```bash
# Para ejecutar en desktop
./build.sh desktop

# Para iniciar servidor web
./build.sh web

# Para instrucciones de Android
./build.sh android
```

## Estructura del Proyecto

```
src/
├── components/          # Componentes reutilizables de la UI
│   ├── add_transaction_form.py
│   ├── transaction_item.py
│   └── dashboard.py
└── utils/              # Funciones de utilidad
    └── database.py
```

## Contribuciones

Las contribuciones son bienvenidas. Por favor abre un issue o un pull request para discutir cambios.