@echo off
echo ================================================
echo VOCA AI - Starting Application
echo ================================================
echo.
echo Installing dependencies...
pip install -r requirements.txt
echo.
echo Starting Flask server...
echo.
echo ================================================
echo VOCA AI is running at http://localhost:5000
echo ================================================
echo.
echo Press Ctrl+C to stop the server
echo.
python app.py
