@echo off
chcp 65001 >nul
:menu
cls
echo ╔══════════════════════════════════════════════════════════════════════╗
echo ║                           AutoClicker v1.0                          ║
echo ║                     Выберите версию для запуска                     ║
echo ╠══════════════════════════════════════════════════════════════════════╣
echo ║                                                                      ║
echo ║  1. 🌐 Веб-интерфейс (с терминалом)                                ║
echo ║                                                                      ║
echo ║  2. 🌐 Веб-интерфейс (тихий режим)                                 ║
echo ║                                                                      ║
echo ║  3. 💻 Консольная версия                                            ║
echo ║                                                                      ║
echo ║  4. 🖼️  GUI версия (tkinter)                                        ║
echo ║                                                                      ║
echo ║  5. 📁 Открыть папку с файлами                                      ║
echo ║                                                                      ║
echo ║  0. ❌ Выход                                                        ║
echo ║                                                                      ║
echo ╚══════════════════════════════════════════════════════════════════════╝
echo.
set /p choice="Введите номер (0-5): "

if "%choice%"=="1" (
    echo Запуск веб-интерфейса с терминалом...
    start "" "dist\AutoClicker_Web.exe"
    goto menu
)
if "%choice%"=="2" (
    echo Запуск веб-интерфейса в тихом режиме...
    start "" "dist\AutoClicker_Web_Silent.exe"
    goto menu
)
if "%choice%"=="3" (
    echo Запуск консольной версии...
    "dist\AutoClicker_Console.exe"
    pause
    goto menu
)
if "%choice%"=="4" (
    echo Запуск GUI версии...
    start "" "dist\AutoClicker_GUI.exe"
    goto menu
)
if "%choice%"=="5" (
    echo Открытие папки с файлами...
    start "" "dist"
    goto menu
)
if "%choice%"=="0" (
    echo Выход из программы...
    exit /b
)

echo Неправильный выбор. Попробуйте снова.
pause
goto menu
