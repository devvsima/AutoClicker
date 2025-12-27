import json
import os
import threading
import time

from pynput import keyboard, mouse
from pynput.mouse import Button


class ConsoleAutoClicker:
    def __init__(self):
        self.is_clicking = False
        self.click_thread = None
        self.hotkey_listener = None

        # Настройки по умолчанию
        self.settings = {
            "click_interval": 1.0,
            "click_count": 0,  # 0 = бесконечно
            "click_type": "left",
            "x_position": 100,
            "y_position": 100,
            "start_hotkey": "f6",
            "stop_hotkey": "f7",
            "use_custom_position": False,
        }

        self.load_settings()

    def print_menu(self):
        """Вывод главного меню"""
        os.system("cls" if os.name == "nt" else "clear")
        print("=" * 50)
        print("           🖱️  AutoClicker v1.0")
        print("=" * 50)
        print()
        print("Текущие настройки:")
        print(f"  Интервал между кликами: {self.settings['click_interval']} сек")
        count_display = (
            self.settings['click_count']
            if self.settings['click_count'] > 0
            else 'Бесконечно'
        )
        print(f"  Количество кликов: {count_display}")
        print(f"  Тип клика: {self.settings['click_type']}")
        if self.settings["use_custom_position"]:
            x_pos = self.settings['x_position']
            y_pos = self.settings['y_position']
            print(f"  Позиция: ({x_pos}, {y_pos})")
        else:
            print("  Позиция: Текущая позиция мыши")
        start_key = self.settings['start_hotkey'].upper()
        stop_key = self.settings['stop_hotkey'].upper()
        print(f"  Горячие клавиши: Запуск - {start_key}, Остановка - {stop_key}")
        print()

        if self.is_clicking:
            print("🟢 СТАТУС: Автокликер ЗАПУЩЕН")
        else:
            print("🔴 СТАТУС: Автокликер ОСТАНОВЛЕН")
        print()

        print("Меню:")
        print("1. Настроить интервал между кликами")
        print("2. Настроить количество кликов")
        print("3. Выбрать тип клика")
        print("4. Настроить позицию кликов")
        print("5. Настроить горячие клавиши")
        print("6. Запустить автокликер")
        print("7. Остановить автокликер")
        print("8. Сохранить настройки")
        print("9. Загрузить настройки")
        print("0. Выход")
        print()

    def setup_hotkeys(self):
        """Настройка глобальных горячих клавиш"""
        if self.hotkey_listener:
            self.hotkey_listener.stop()

        def on_key_press(key):
            try:
                key_name = (
                    key.char
                    if hasattr(key, "char") and key.char
                    else str(key).split(".")[-1].lower()
                )

                if key_name == self.settings["start_hotkey"]:
                    if not self.is_clicking:
                        self.start_clicking()
                        key_upper = self.settings['start_hotkey'].upper()
                        print(f"\n🟢 Автокликер запущен горячей клавишей {key_upper}")
                elif key_name == self.settings["stop_hotkey"]:
                    if self.is_clicking:
                        self.stop_clicking()
                        key_upper = self.settings['stop_hotkey'].upper()
                        print(f"\n🔴 Автокликер остановлен горячей клавишей {key_upper}")
            except Exception as ex:
                print(f"Hotkey error: {ex}")

        self.hotkey_listener = keyboard.Listener(on_press=on_key_press)
        self.hotkey_listener.start()

    def start_clicking(self):
        """Запуск автокликера"""
        if self.is_clicking:
            return False

        self.is_clicking = True
        self.click_thread = threading.Thread(target=self.clicking_loop, daemon=True)
        self.click_thread.start()
        return True

    def stop_clicking(self):
        """Остановка автокликера"""
        self.is_clicking = False
        return True

    def clicking_loop(self):
        """Основной цикл кликов"""
        mouse_controller = mouse.Controller()
        click_count = 0
        total_clicks = self.settings["click_count"]

        # Определение типа клика
        if self.settings["click_type"] == "left":
            button = Button.left
        elif self.settings["click_type"] == "right":
            button = Button.right
        else:
            button = Button.middle

        stop_key = self.settings['stop_hotkey'].upper()
        print(f"\n🚀 Автокликер запущен! Нажмите {stop_key} для остановки")

        while self.is_clicking:
            # Проверка лимита кликов
            if total_clicks > 0 and click_count >= total_clicks:
                self.is_clicking = False
                print(f"\n✅ Выполнено {click_count} кликов. Автокликер остановлен.")
                break

            try:
                # Определение позиции клика
                if self.settings["use_custom_position"]:
                    mouse_controller.position = (
                        self.settings["x_position"],
                        self.settings["y_position"],
                    )

                # Выполнение клика
                mouse_controller.click(button)
                click_count += 1

                print(f"\rКликов выполнено: {click_count}", end="", flush=True)

                # Задержка между кликами
                time.sleep(self.settings["click_interval"])

            except Exception as e:
                print(f"\n❌ Ошибка при клике: {e}")
                break

    def get_current_position(self):
        """Получить текущую позицию мыши"""
        position = mouse.Controller().position
        return {"x": int(position[0]), "y": int(position[1])}

    def save_settings(self):
        """Сохранение настроек в файл"""
        try:
            with open("autoclicker_settings.json", "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"❌ Ошибка сохранения настроек: {e}")
            return False

    def load_settings(self):
        """Загрузка настроек из файла"""
        try:
            if os.path.exists("autoclicker_settings.json"):
                with open("autoclicker_settings.json", "r", encoding="utf-8") as f:
                    loaded_settings = json.load(f)
                    self.settings.update(loaded_settings)
                return True
        except Exception as e:
            print(f"❌ Ошибка загрузки настроек: {e}")
        return False

    def configure_interval(self):
        """Настройка интервала между кликами"""
        try:
            current = self.settings["click_interval"]
            new_interval = input(
                f"Введите интервал между кликами в секундах (текущий: {current}): "
            )
            if new_interval.strip():
                interval = float(new_interval)
                if interval > 0:
                    self.settings["click_interval"] = interval
                    print(f"✅ Интервал установлен: {interval} сек")
                else:
                    print("❌ Интервал должен быть больше 0")
        except ValueError:
            print("❌ Неверный формат числа")
        input("\nНажмите Enter для продолжения...")

    def configure_count(self):
        """Настройка количества кликов"""
        try:
            current = self.settings["click_count"]
            current_text = str(current) if current > 0 else "бесконечно"
            prompt = (
                f"Введите количество кликов "
                f"(текущее: {current_text}, 0 = бесконечно): "
            )
            new_count = input(prompt)
            if new_count.strip():
                count = int(new_count)
                if count >= 0:
                    self.settings["click_count"] = count
                    count_text = str(count) if count > 0 else "бесконечно"
                    print(f"✅ Количество кликов установлено: {count_text}")
                else:
                    print("❌ Количество кликов не может быть отрицательным")
        except ValueError:
            print("❌ Неверный формат числа")
        input("\nНажмите Enter для продолжения...")

    def configure_click_type(self):
        """Настройка типа клика"""
        print("\nВыберите тип клика:")
        print("1. Левый клик")
        print("2. Правый клик")
        print("3. Средний клик")

        choice = input("Ваш выбор (1-3): ")

        if choice == "1":
            self.settings["click_type"] = "left"
            print("✅ Установлен левый клик")
        elif choice == "2":
            self.settings["click_type"] = "right"
            print("✅ Установлен правый клик")
        elif choice == "3":
            self.settings["click_type"] = "middle"
            print("✅ Установлен средний клик")
        else:
            print("❌ Неверный выбор")

        input("\nНажмите Enter для продолжения...")

    def configure_position(self):
        """Настройка позиции кликов"""
        print("\nВыберите режим позиционирования:")
        print("1. Использовать текущую позицию мыши")
        print("2. Использовать фиксированную позицию")
        print("3. Получить текущую позицию мыши и сохранить как фиксированную")

        choice = input("Ваш выбор (1-3): ")

        if choice == "1":
            self.settings["use_custom_position"] = False
            print("✅ Будет использоваться текущая позиция мыши")
        elif choice == "2":
            try:
                x_curr = self.settings['x_position']
                x_prompt = f"Введите X координату (текущая: {x_curr}): "
                x = int(input(x_prompt))
                y_curr = self.settings['y_position']
                y_prompt = f"Введите Y координату (текущая: {y_curr}): "
                y = int(input(y_prompt))
                self.settings["x_position"] = x
                self.settings["y_position"] = y
                self.settings["use_custom_position"] = True
                print(f"✅ Установлена фиксированная позиция: ({x}, {y})")
            except ValueError:
                print("❌ Неверный формат координат")
        elif choice == "3":
            print("Установите мышь в нужную позицию и нажмите Enter...")
            input()
            pos = self.get_current_position()
            self.settings["x_position"] = pos["x"]
            self.settings["y_position"] = pos["y"]
            self.settings["use_custom_position"] = True
            print(f"✅ Сохранена текущая позиция: ({pos['x']}, {pos['y']})")
        else:
            print("❌ Неверный выбор")

        input("\nНажмите Enter для продолжения...")

    def configure_hotkeys(self):
        """Настройка горячих клавиш"""
        print("\nТекущие горячие клавиши:")
        print(f"Запуск: {self.settings['start_hotkey'].upper()}")
        print(f"Остановка: {self.settings['stop_hotkey'].upper()}")
        print()

        start_key = (
            input("Введите клавишу запуска (например, f6, f1, space): ").lower().strip()
        )
        if start_key:
            self.settings["start_hotkey"] = start_key

        stop_key = (
            input("Введите клавишу остановки (например, f7, f2, esc): ").lower().strip()
        )
        if stop_key:
            self.settings["stop_hotkey"] = stop_key

        self.setup_hotkeys()
        s_key = self.settings['start_hotkey'].upper()
        st_key = self.settings['stop_hotkey'].upper()
        print(f"✅ Горячие клавиши обновлены: Запуск - {s_key}, Остановка - {st_key}")

        input("\nНажмите Enter для продолжения...")

    def run(self):
        """Главный цикл программы"""
        self.setup_hotkeys()

        while True:
            self.print_menu()
            choice = input("Выберите действие (0-9): ")

            if choice == "1":
                self.configure_interval()
            elif choice == "2":
                self.configure_count()
            elif choice == "3":
                self.configure_click_type()
            elif choice == "4":
                self.configure_position()
            elif choice == "5":
                self.configure_hotkeys()
            elif choice == "6":
                if not self.is_clicking:
                    self.start_clicking()
                    print("✅ Автокликер запущен!")
                else:
                    print("⚠️ Автокликер уже запущен")
                input("\nНажмите Enter для продолжения...")
            elif choice == "7":
                if self.is_clicking:
                    self.stop_clicking()
                    print("✅ Автокликер остановлен!")
                else:
                    print("⚠️ Автокликер уже остановлен")
                input("\nНажмите Enter для продолжения...")
            elif choice == "8":
                if self.save_settings():
                    print("✅ Настройки сохранены!")
                else:
                    print("❌ Ошибка сохранения настроек")
                input("\nНажмите Enter для продолжения...")
            elif choice == "9":
                if self.load_settings():
                    print("✅ Настройки загружены!")
                    self.setup_hotkeys()
                else:
                    print("❌ Ошибка загрузки настроек")
                input("\nНажмите Enter для продолжения...")
            elif choice == "0":
                self.stop_clicking()
                if self.hotkey_listener:
                    self.hotkey_listener.stop()
                print("👋 До свидания!")
                break
            else:
                print("❌ Неверный выбор")
                input("\nНажмите Enter для продолжения...")


if __name__ == "__main__":
    try:
        app = ConsoleAutoClicker()
        app.run()
    except KeyboardInterrupt:
        print("\n\n👋 Программа прервана пользователем")
    except Exception as e:
        print(f"\n❌ Произошла ошибка: {e}")
        input("Нажмите Enter для выхода...")
