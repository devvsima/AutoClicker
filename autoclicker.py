import json
import os
import threading
import time
import tkinter as tk
from tkinter import messagebox, ttk

from pynput import keyboard, mouse
from pynput.mouse import Button
from pynput.mouse import Listener as MouseListener


class AutoClicker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AutoClicker v1.0")
        self.root.geometry("450x550")
        self.root.resizable(False, False)

        # Состояние автокликера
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
        self.create_widgets()
        self.setup_hotkeys()

    def create_widgets(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Заголовок
        title_label = ttk.Label(
            main_frame, text="AutoClicker", font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

        # Настройки кликов
        click_frame = ttk.LabelFrame(main_frame, text="Настройки кликов", padding="10")
        click_frame.grid(
            row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10)
        )

        # Интервал между кликами
        ttk.Label(click_frame, text="Интервал (сек):").grid(
            row=0, column=0, sticky=tk.W, pady=2
        )
        self.interval_var = tk.DoubleVar(value=self.settings["click_interval"])
        interval_spinbox = ttk.Spinbox(
            click_frame,
            from_=0.01,
            to=60.0,
            increment=0.1,
            textvariable=self.interval_var,
            width=10,
        )
        interval_spinbox.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=2)

        # Количество кликов
        ttk.Label(click_frame, text="Количество кликов:").grid(
            row=1, column=0, sticky=tk.W, pady=2
        )
        self.count_var = tk.IntVar(value=self.settings["click_count"])
        count_spinbox = ttk.Spinbox(
            click_frame,
            from_=0,
            to=10000,
            increment=1,
            textvariable=self.count_var,
            width=10,
        )
        count_spinbox.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        ttk.Label(click_frame, text="(0 = бесконечно)", font=("Arial", 8)).grid(
            row=1, column=2, sticky=tk.W, padx=(5, 0)
        )

        # Тип клика
        ttk.Label(click_frame, text="Тип клика:").grid(
            row=2, column=0, sticky=tk.W, pady=2
        )
        self.click_type_var = tk.StringVar(value=self.settings["click_type"])
        click_type_combo = ttk.Combobox(
            click_frame,
            textvariable=self.click_type_var,
            values=["left", "right", "middle"],
            state="readonly",
            width=8,
        )
        click_type_combo.grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=2)

        # Позиция кликов
        position_frame = ttk.LabelFrame(main_frame, text="Позиция кликов", padding="10")
        position_frame.grid(
            row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10)
        )

        # Чекбокс для использования текущей позиции мыши
        self.use_current_pos_var = tk.BooleanVar(
            value=not self.settings["use_custom_position"]
        )
        current_pos_check = ttk.Checkbutton(
            position_frame,
            text="Использовать текущую позицию мыши",
            variable=self.use_current_pos_var,
            command=self.toggle_position_mode,
        )
        current_pos_check.grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))

        # Координаты X и Y
        ttk.Label(position_frame, text="X:").grid(row=1, column=0, sticky=tk.W, pady=2)
        self.x_var = tk.IntVar(value=self.settings["x_position"])
        self.x_spinbox = ttk.Spinbox(
            position_frame,
            from_=0,
            to=9999,
            increment=1,
            textvariable=self.x_var,
            width=8,
        )
        self.x_spinbox.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=2)

        ttk.Label(position_frame, text="Y:").grid(row=2, column=0, sticky=tk.W, pady=2)
        self.y_var = tk.IntVar(value=self.settings["y_position"])
        self.y_spinbox = ttk.Spinbox(
            position_frame,
            from_=0,
            to=9999,
            increment=1,
            textvariable=self.y_var,
            width=8,
        )
        self.y_spinbox.grid(row=2, column=1, sticky=tk.W, padx=(10, 0), pady=2)

        # Кнопка для получения текущей позиции
        get_pos_btn = ttk.Button(
            position_frame,
            text="Получить текущую позицию",
            command=self.get_current_position,
        )
        get_pos_btn.grid(row=3, column=0, columnspan=2, pady=(10, 0))

        # Горячие клавиши
        hotkey_frame = ttk.LabelFrame(main_frame, text="Горячие клавиши", padding="10")
        hotkey_frame.grid(
            row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10)
        )

        # Клавиша запуска
        ttk.Label(hotkey_frame, text="Запуск:").grid(
            row=0, column=0, sticky=tk.W, pady=2
        )
        self.start_hotkey_var = tk.StringVar(value=self.settings["start_hotkey"])
        self.start_hotkey_entry = ttk.Entry(
            hotkey_frame, textvariable=self.start_hotkey_var, width=10
        )
        self.start_hotkey_entry.grid(row=0, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        self.start_hotkey_entry.bind(
            "<KeyPress>", lambda e: self.capture_hotkey(e, "start")
        )

        # Клавиша остановки
        ttk.Label(hotkey_frame, text="Остановка:").grid(
            row=1, column=0, sticky=tk.W, pady=2
        )
        self.stop_hotkey_var = tk.StringVar(value=self.settings["stop_hotkey"])
        self.stop_hotkey_entry = ttk.Entry(
            hotkey_frame, textvariable=self.stop_hotkey_var, width=10
        )
        self.stop_hotkey_entry.grid(row=1, column=1, sticky=tk.W, padx=(10, 0), pady=2)
        self.stop_hotkey_entry.bind(
            "<KeyPress>", lambda e: self.capture_hotkey(e, "stop")
        )

        ttk.Label(
            hotkey_frame,
            text="Нажмите в поле и затем нужную клавишу",
            font=("Arial", 8),
        ).grid(row=2, column=0, columnspan=2, pady=(5, 0))

        # Кнопки управления
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=4, column=0, columnspan=2, pady=(0, 10))

        self.start_button = ttk.Button(
            control_frame, text="Запустить", command=self.start_clicking, width=15
        )
        self.start_button.grid(row=0, column=0, padx=(0, 10))

        self.stop_button = ttk.Button(
            control_frame,
            text="Остановить",
            command=self.stop_clicking,
            width=15,
            state="disabled",
        )
        self.stop_button.grid(row=0, column=1)

        # Статус
        self.status_var = tk.StringVar(value="Готов к работе")
        status_label = ttk.Label(
            main_frame,
            textvariable=self.status_var,
            font=("Arial", 9),
            foreground="green",
        )
        status_label.grid(row=5, column=0, columnspan=2, pady=(0, 10))

        # Кнопки сохранения/загрузки настроек
        settings_frame = ttk.Frame(main_frame)
        settings_frame.grid(row=6, column=0, columnspan=2)

        save_btn = ttk.Button(
            settings_frame,
            text="Сохранить настройки",
            command=self.save_settings,
            width=15,
        )
        save_btn.grid(row=0, column=0, padx=(0, 10))

        load_btn = ttk.Button(
            settings_frame,
            text="Загрузить настройки",
            command=self.load_settings,
            width=15,
        )
        load_btn.grid(row=0, column=1)

        # Инициализация состояния полей позиции
        self.toggle_position_mode()

    def toggle_position_mode(self):
        """Переключение между режимами позиционирования"""
        if self.use_current_pos_var.get():
            self.x_spinbox.config(state="disabled")
            self.y_spinbox.config(state="disabled")
        else:
            self.x_spinbox.config(state="normal")
            self.y_spinbox.config(state="normal")

    def get_current_position(self):
        """Получить текущую позицию мыши"""

        def get_pos():
            position = mouse.Controller().position
            self.x_var.set(int(position[0]))
            self.y_var.set(int(position[1]))
            self.status_var.set(
                f"Позиция обновлена: ({int(position[0])}, {int(position[1])})"
            )

        # Небольшая задержка чтобы пользователь успел убрать мышь с кнопки
        self.root.after(1000, get_pos)
        self.status_var.set("Получение позиции через 1 секунду...")

    def capture_hotkey(self, event, hotkey_type):
        """Захват нажатой клавиши для горячих клавиш"""
        key_name = event.keysym.lower()
        if hotkey_type == "start":
            self.start_hotkey_var.set(key_name)
        else:
            self.stop_hotkey_var.set(key_name)
        self.setup_hotkeys()
        return "break"  # Предотвращаем ввод символа в поле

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

                if key_name == self.start_hotkey_var.get():
                    if not self.is_clicking:
                        self.root.after(0, self.start_clicking)
                elif key_name == self.stop_hotkey_var.get():
                    if self.is_clicking:
                        self.root.after(0, self.stop_clicking)
            except Exception:
                pass

        self.hotkey_listener = keyboard.Listener(on_press=on_key_press)
        self.hotkey_listener.start()

    def start_clicking(self):
        """Запуск автокликера"""
        if self.is_clicking:
            return

        try:
            # Обновление настроек из интерфейса
            self.settings["click_interval"] = self.interval_var.get()
            self.settings["click_count"] = self.count_var.get()
            self.settings["click_type"] = self.click_type_var.get()
            self.settings["x_position"] = self.x_var.get()
            self.settings["y_position"] = self.y_var.get()
            self.settings["use_custom_position"] = not self.use_current_pos_var.get()

            self.is_clicking = True
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.status_var.set("Автокликер запущен")

            # Запуск в отдельном потоке
            self.click_thread = threading.Thread(target=self.clicking_loop, daemon=True)
            self.click_thread.start()

        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось запустить автокликер: {str(e)}")

    def stop_clicking(self):
        """Остановка автокликера"""
        self.is_clicking = False
        self.start_button.config(state="normal")
        self.stop_button.config(state="disabled")
        self.status_var.set("Автокликер остановлен")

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

        while self.is_clicking:
            # Проверка лимита кликов
            if total_clicks > 0 and click_count >= total_clicks:
                self.root.after(0, self.stop_clicking)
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

                # Обновление статуса
                if total_clicks > 0:
                    status = f"Выполнено кликов: {click_count}/{total_clicks}"
                else:
                    status = f"Выполнено кликов: {click_count}"
                self.root.after(0, lambda: self.status_var.set(status))

                # Задержка между кликами
                time.sleep(self.settings["click_interval"])

            except Exception as e:
                self.root.after(
                    0,
                    lambda: messagebox.showerror(
                        "Ошибка", f"Ошибка при клике: {str(e)}"
                    ),
                )
                break

    def save_settings(self):
        """Сохранение настроек в файл"""
        try:
            # Обновление настроек из интерфейса
            self.settings["click_interval"] = self.interval_var.get()
            self.settings["click_count"] = self.count_var.get()
            self.settings["click_type"] = self.click_type_var.get()
            self.settings["x_position"] = self.x_var.get()
            self.settings["y_position"] = self.y_var.get()
            self.settings["start_hotkey"] = self.start_hotkey_var.get()
            self.settings["stop_hotkey"] = self.stop_hotkey_var.get()
            self.settings["use_custom_position"] = not self.use_current_pos_var.get()

            with open("autoclicker_settings.json", "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)

            self.status_var.set("Настройки сохранены")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить настройки: {str(e)}")

    def load_settings(self):
        """Загрузка настроек из файла"""
        try:
            if os.path.exists("autoclicker_settings.json"):
                with open("autoclicker_settings.json", "r", encoding="utf-8") as f:
                    self.settings.update(json.load(f))

                # Обновление интерфейса
                self.interval_var.set(self.settings["click_interval"])
                self.count_var.set(self.settings["click_count"])
                self.click_type_var.set(self.settings["click_type"])
                self.x_var.set(self.settings["x_position"])
                self.y_var.set(self.settings["y_position"])
                self.start_hotkey_var.set(self.settings["start_hotkey"])
                self.stop_hotkey_var.set(self.settings["stop_hotkey"])
                self.use_current_pos_var.set(not self.settings["use_custom_position"])

                self.toggle_position_mode()
                self.setup_hotkeys()
                self.status_var.set("Настройки загружены")

        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить настройки: {str(e)}")

    def on_closing(self):
        """Обработка закрытия приложения"""
        self.is_clicking = False
        if self.hotkey_listener:
            self.hotkey_listener.stop()
        self.root.destroy()

    def run(self):
        """Запуск приложения"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()


if __name__ == "__main__":
    app = AutoClicker()
    app.run()
