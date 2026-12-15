@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Dang tao bieu tuong "On tap Tin hoc" tren Desktop...
python -X utf8 tao_loi_tat.py %*
echo.
echo Xong. Tu nay chi can bam dup bieu tuong "On tap Tin hoc" tren Desktop.
echo Muon app tu mo moi khi bat may: chay lenh  "Tao loi tat Desktop.bat" --startup
pause
