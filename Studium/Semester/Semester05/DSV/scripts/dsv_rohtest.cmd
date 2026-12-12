@echo off
rem Stream-Deck-Taste (Windows): Roh-Test fuer das Wave XLR in eigenem Fenster
chcp 65001 >nul
cd /d "%~dp0"
python dsv_rohtest.py --device "Wave:XLR" --pause
