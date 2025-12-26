#!/bin/bash
# Build script for Flet Android app

echo "Building Flet app for Android..."

# Ensure we're in the correct directory
cd /home/ivan/Documentos/Projects/ControlGastos_25_Dic

# Activate virtual environment
source venv/bin/activate

# Check if flet is installed
if ! command -v flet &> /dev/null
then
    echo "Flet could not be found. Please install it first."
    exit 1
fi

echo "Flet is available. Preparing for Android build..."

# Instructions for the user
echo ""
echo "To build for Android, please follow these steps:"
echo "1. Install Android Studio and set up the Android SDK"
echo "2. Connect your Android device or start an emulator"
echo "3. Run the following command:"
echo "   flet build android"
echo ""
echo "Alternatively, you can run the app directly on Android with:"
echo "   flet run main.py --android"
echo ""
echo "For more information about Android deployment, see:"
echo "https://flet.dev/docs/guides/python/mobile-apps/"