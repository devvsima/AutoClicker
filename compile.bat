@echo off
echo.
echo ========================================
echo     AutoClicker v1.0 - Compiler
echo ========================================
echo.
echo Компиляция автокликера в .exe файлы...
echo.

echo [1/4] Компиляция консольной версии...
.venv\Scripts\pyinstaller.exe --onefile --name "AutoClicker_Console" --hidden-import "pynput.mouse._win32" --hidden-import "pynput.keyboard._win32" console_autoclicker.py
if %errorlevel% neq 0 (
    echo ОШИБКА: Не удалось скомпилировать консольную версию
    pause
    exit /b 1
)
echo ✓ Консольная версия готова!
echo.

echo [2/4] Компиляция веб-версии...
.venv\Scripts\pyinstaller.exe --onefile --name "AutoClicker_Web" --add-data "templates;templates" --add-data "static;static" --hidden-import "pynput.mouse._win32" --hidden-import "pynput.keyboard._win32" --hidden-import "flask" --hidden-import "flask_cors" web_autoclicker.py
if %errorlevel% neq 0 (
    echo ОШИБКА: Не удалось скомпилировать веб-версию
    pause
    exit /b 1
)
echo ✓ Веб-версия готова!
echo.

echo [3/4] Компиляция веб-версии (тихий режим)...
.venv\Scripts\pyinstaller.exe --onefile --windowed --name "AutoClicker_Web_Silent" --add-data "templates;templates" --add-data "static;static" --hidden-import "pynput.mouse._win32" --hidden-import "pynput.keyboard._win32" --hidden-import "flask" --hidden-import "flask_cors" web_autoclicker_silent.py
if %errorlevel% neq 0 (
    echo ОШИБКА: Не удалось скомпилировать тихую веб-версию
    pause
    exit /b 1
)
echo ✓ Тихая веб-версия готова!
echo.

echo [4/4] Компиляция GUI версии...
.venv\Scripts\pyinstaller.exe --onefile --name "AutoClicker_GUI" --windowed --hidden-import "pynput.mouse._win32" --hidden-import "pynput.keyboard._win32" autoclicker.py
if %errorlevel% neq 0 (
    echo ОШИБКА: Не удалось скомпилировать GUI версию
    pause
    exit /b 1
)
echo ✓ GUI версия готова!
echo.

echo ========================================
echo           КОМПИЛЯЦИЯ ЗАВЕРШЕНА!
echo ========================================
echo.
echo Исполняемые файлы созданы в папке 'dist':
echo.
echo • AutoClicker_Console.exe     - Консольная версия
echo • AutoClicker_Web.exe         - Веб-версия (с консолью)
echo • AutoClicker_Web_Silent.exe  - Веб-версия (без консоли)
echo • AutoClicker_GUI.exe         - GUI версия
echo.
echo Рекомендуется использовать AutoClicker_Web_Silent.exe
echo для лучшего пользовательского опыта!
echo.

if exist "dist" (
    echo Открываю папку с .exe файлами...
    explorer dist
)

echo.
pause
