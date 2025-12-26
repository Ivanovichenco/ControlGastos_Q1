#!/bin/bash
# Build script to create an executable for Ubuntu

echo "Building Ubuntu executable for Control de Gastos..."
echo "=================================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found. Please create it first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Install PyInstaller if not already installed
if ! command -v pyinstaller &> /dev/null; then
    echo "Installing PyInstaller..."
    pip install pyinstaller
fi

echo "Starting build process..."

# Create the executable using PyInstaller
pyinstaller \
    --name="ControlGastos" \
    --onefile \
    --windowed \
    --add-data="src:src" \
    --add-data=".env:.env" \
    --hidden-import=flet \
    --hidden-import=dotenv \
    --hidden-import=supabase \
    --hidden-import=asyncio \
    main.py

if [ $? -eq 0 ]; then
    echo ""
    echo "Build completed successfully!"
    echo "The executable is located at: dist/ControlGastos"
    echo ""
    echo "To run the application:"
    echo "  cd dist"
    echo "  ./ControlGastos"
    echo ""
    echo "Note: You will need to ensure your .env file with Supabase credentials"
    echo "is in the same directory as the executable or the application won't work."
else
    echo "Build failed!"
    exit 1
fi