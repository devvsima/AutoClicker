@echo off
echo.
echo ========================================
echo     AutoClicker v1.0 - Packager
echo ========================================
echo.

REM Создаем папку для релиза
if exist "AutoClicker_Release" rmdir /s /q "AutoClicker_Release"
mkdir "AutoClicker_Release"

echo Копирование исполняемых файлов...
copy "dist\AutoClicker_Console.exe" "AutoClicker_Release\"
copy "dist\AutoClicker_Web.exe" "AutoClicker_Release\"
copy "dist\AutoClicker_Web_Silent.exe" "AutoClicker_Release\"
copy "dist\AutoClicker_GUI.exe" "AutoClicker_Release\"

echo Копирование логотипа...
copy "logo.svg" "AutoClicker_Release\"

echo Создание инструкций по использованию...
echo # AutoClicker v1.0 - Готовые к использованию файлы > "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 🖱️ Добро пожаловать в AutoClicker v1.0! >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo В этой папке находятся готовые исполняемые файлы: >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 🌟 AutoClicker_Web_Silent.exe - РЕКОМЕНДУЕТСЯ >> "AutoClicker_Release\README.txt"
echo    * Современный веб-интерфейс с красивым дизайном >> "AutoClicker_Release\README.txt"
echo    * Автоматически открывает браузер >> "AutoClicker_Release\README.txt"
echo    * Работает без видимого терминала >> "AutoClicker_Release\README.txt"
echo    * Анимированный логотип и плавные эффекты >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 🌐 AutoClicker_Web.exe - Веб-версия с терминалом >> "AutoClicker_Release\README.txt"
echo    * Веб-интерфейс с видимым терминалом для отладки >> "AutoClicker_Release\README.txt"
echo    * Ручное открытие браузера >> "AutoClicker_Release\README.txt"
echo    * Подходит для разработчиков >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 💻 AutoClicker_Console.exe - Консольная версия >> "AutoClicker_Release\README.txt"
echo    * Полнофункциональное меню в командной строке >> "AutoClicker_Release\README.txt"
echo    * Лучшая совместимость со всеми системами >> "AutoClicker_Release\README.txt"
echo    * Не требует браузера >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 🖼️ AutoClicker_GUI.exe - Графическая версия >> "AutoClicker_Release\README.txt"
echo    * Оконное приложение с графическим интерфейсом >> "AutoClicker_Release\README.txt"
echo    * Может не работать на некоторых системах >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo ⌨️ ГОРЯЧИЕ КЛАВИШИ ПО УМОЛЧАНИЮ: >> "AutoClicker_Release\README.txt"
echo * F6 - Запуск автокликера >> "AutoClicker_Release\README.txt"
echo * F7 - Остановка автокликера >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo ⚙️ ВОЗМОЖНОСТИ: >> "AutoClicker_Release\README.txt"
echo * Интервал между кликами: от 0.01 до 60 секунд >> "AutoClicker_Release\README.txt"
echo * Тип клика: левый, правый или средний >> "AutoClicker_Release\README.txt"
echo * Позиция: текущая позиция мыши или фиксированные координаты >> "AutoClicker_Release\README.txt"
echo * Количество кликов: ограниченное или бесконечно >> "AutoClicker_Release\README.txt"
echo * Горячие клавиши можно изменить в настройках >> "AutoClicker_Release\README.txt"
echo * Автоматическое сохранение настроек >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 🛡️ БЕЗОПАСНОСТЬ: >> "AutoClicker_Release\README.txt"
echo * Все файлы безопасны и не содержат вирусов >> "AutoClicker_Release\README.txt"
echo * Настройки сохраняются только локально >> "AutoClicker_Release\README.txt"
echo * Не отправляет данные в интернет >> "AutoClicker_Release\README.txt"
echo * Открытый исходный код >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo ⚠️ ВАЖНО: >> "AutoClicker_Release\README.txt"
echo * Используйте ответственно >> "AutoClicker_Release\README.txt"
echo * Не используйте в играх где это запрещено >> "AutoClicker_Release\README.txt"
echo * Убедитесь что знаете как остановить автокликер >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 📞 ПОДДЕРЖКА: >> "AutoClicker_Release\README.txt"
echo * Версия: 1.0 >> "AutoClicker_Release\README.txt"
echo * Дата: Сентябрь 2025 >> "AutoClicker_Release\README.txt"
echo. >> "AutoClicker_Release\README.txt"
echo 🚀 РЕКОМЕНДАЦИЯ: Начните с AutoClicker_Web_Silent.exe! >> "AutoClicker_Release\README.txt"

echo.
echo ========================================
echo         УПАКОВКА ЗАВЕРШЕНА!
echo ========================================
echo.
echo Релизная версия создана в папке "AutoClicker_Release"
echo.
echo Содержимое релиза:
dir "AutoClicker_Release" /b
echo.
echo 🌟 РЕКОМЕНДАЦИЯ: Используйте AutoClicker_Web_Silent.exe
echo    для лучшего пользовательского опыта!
echo.
echo Теперь вы можете:
echo 1. Скопировать папку "AutoClicker_Release" на любой компьютер
echo 2. Запустить любой из .exe файлов без установки Python
echo 3. Поделиться автокликером с друзьями
echo 4. Загрузить на GitHub или другие платформы
echo.
echo Открываю папку с релизом...
explorer "AutoClicker_Release"
echo.
pause
