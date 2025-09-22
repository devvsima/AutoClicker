@echo off
echo.
echo ========================================
echo     AutoClicker v1.0 - Launcher
echo ========================================
echo.
echo Выберите версию для запуска:
echo.
echo 1. Веб-интерфейс (рекомендуется)
echo 2. Консольная версия
echo 3. GUI версия (tkinter)
echo 4. Выход
echo.
set /p choice="Ваш выбор (1-4): "

if "%choice%"=="1" goto web
if "%choice%"=="2" goto console
if "%choice%"=="3" goto gui
if "%choice%"=="4" goto exit
goto invalid

:web
echo.
echo Запуск веб-интерфейса...
echo Откройте браузер и перейдите на http://localhost:5000
echo Для остановки нажмите Ctrl+C
echo.
.venv\Scripts\python.exe web_autoclicker.py
goto end

:console
echo.
echo Запуск консольной версии...
echo.
.venv\Scripts\python.exe console_autoclicker.py
goto end

:gui
echo.
echo Запуск GUI версии...
echo.
.venv\Scripts\python.exe autoclicker.py
goto end

:invalid
echo.
echo Неверный выбор! Попробуйте снова.
pause
goto start

:exit
echo.
echo До свидания!
goto end

:end
echo.
pause
