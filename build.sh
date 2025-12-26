#!/bin/bash
# Build script for Flet app (all platforms)

echo "Flet Expense Control App - Build Script"
echo "========================================"

# Function to display usage
usage() {
    echo "Usage: $0 [web|desktop|android]"
    echo "  web      - Build for web deployment"
    echo "  desktop  - Run for desktop (Ubuntu)"
    echo "  android  - Instructions for Android deployment"
    echo "  help     - Show this help message"
    exit 1
}

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Error: Virtual environment not found. Please run setup first."
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

case "$1" in
    web)
        echo "Starting web server..."
        echo "App will be available at http://localhost:8080"
        flet run main.py --web
        ;;
    desktop)
        echo "Starting desktop app..."
        python main.py
        ;;
    android)
        echo "For Android deployment:"
        echo "1. Install Android Studio and set up the Android SDK"
        echo "2. Connect your Android device or start an emulator"
        echo "3. Run: flet run main.py --android"
        echo ""
        echo "To build the APK: flet build android"
        ;;
    help|"")
        usage
        ;;
    *)
        echo "Invalid option: $1"
        echo ""
        usage
        ;;
esac