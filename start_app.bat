@echo off
:: This ensures the script runs from the folder it is saved in
cd /d "%~dp0"

@echo off 
echo Starting Docker Containers...
docker compose up -d --build

echo. 
echo Starting Alloy Collector...
echo (This will open in a new window)
:: This is to open a second terminal window to run Alloy so it won't block the script
start "Alloy Collector" cmd /k ".\alloy-windows-amd64.exe run config.alloy"

echo. 
echo All systems are launching!
echo You can close this window, but keep the Alloy window open. 
pause