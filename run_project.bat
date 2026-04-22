@echo off
echo =========================================
echo   Starting Food Tracking System...
echo   (Using Kafka 4.x KRaft Mode)
echo =========================================

echo.
echo [0/3] Killing any old Kafka processes...
taskkill /F /IM java.exe >nul 2>&1
timeout /t 3 /nobreak >nul
echo     Done.

echo.
echo [1/3] Checking Kafka Storage...
if not exist "C:\Users\saish\Documents\kafka\kraft-combined-logs\meta.properties" (
    echo     ERROR: Kafka storage is not formatted!
    echo     Please run this command first in a terminal:
    echo.
    echo     cd C:\Users\saish\Documents\kafka
    echo     powershell -Command "$id = [guid]::NewGuid().ToString(); .\bin\windows\kafka-storage.bat format -t $id -c .\config\server.properties --standalone"
    echo.
    pause
    exit /b 1
) else (
    echo     Storage is ready.
)

echo.
echo [2/3] Starting Kafka Server (KRaft Mode)...
start "Kafka Server" cmd /k "cd /d C:\Users\saish\Documents\kafka && .\bin\windows\kafka-server-start.bat .\config\server.properties"
echo     Waiting 25 seconds for Kafka to be ready...
timeout /t 25 /nobreak >nul

echo.
echo [3/3] Starting Consumer and Producer...
start "Consumer" cmd /k "cd /d ""C:\Users\saish\Documents\Food Tracking System"" && python consumer.py"
timeout /t 5 /nobreak >nul
start "Producer" cmd /k "cd /d ""C:\Users\saish\Documents\Food Tracking System"" && python producer.py"

echo.
echo =========================================
echo   All services are running!
echo   - Kafka Server window: broker logs
echo   - Consumer window: incoming orders
echo   - Producer window: sent orders
echo =========================================
echo.
echo To view the visual dashboard at any time, run:
echo   python dashboard.py
echo.
pause
