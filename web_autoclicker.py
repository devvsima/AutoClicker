import json
import os
import sys
import threading
import time
import webbrowser

from flask import Flask, jsonify, render_template, request, send_from_directory
from flask_cors import CORS
from pynput import keyboard, mouse
from pynput.mouse import Button

app = Flask(__name__)
CORS(app)


class WebAutoClicker:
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
        self.setup_hotkeys()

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
                elif key_name == self.settings["stop_hotkey"]:
                    if self.is_clicking:
                        self.stop_clicking()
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

        while self.is_clicking:
            # Проверка лимита кликов
            if total_clicks > 0 and click_count >= total_clicks:
                self.is_clicking = False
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

                # Задержка между кликами
                time.sleep(self.settings["click_interval"])

            except Exception as e:
                print(f"Ошибка при клике: {e}")
                break

    def get_current_position(self):
        """Получить текущую позицию мыши"""
        position = mouse.Controller().position
        return {"x": int(position[0]), "y": int(position[1])}

    def update_settings(self, new_settings):
        """Обновление настроек"""
        self.settings.update(new_settings)
        self.setup_hotkeys()

    def save_settings(self):
        """Сохранение настроек в файл"""
        try:
            with open("autoclicker_settings.json", "w", encoding="utf-8") as f:
                json.dump(self.settings, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            print(f"Ошибка сохранения настроек: {e}")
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
            print(f"Ошибка загрузки настроек: {e}")
        return False


# Создание экземпляра автокликера
autoclicker = WebAutoClicker()


@app.route("/static/<path:filename>")
def static_files(filename):
    """Обслуживание статических файлов"""
    return send_from_directory("static", filename)


@app.route("/")
def index():
    """Главная страница"""
    return render_template("index.html")


@app.route("/api/status")
def get_status():
    """Получение текущего статуса"""
    return jsonify(
        {"is_clicking": autoclicker.is_clicking, "settings": autoclicker.settings}
    )


@app.route("/api/start", methods=["POST"])
def start_clicking():
    """Запуск автокликера"""
    success = autoclicker.start_clicking()
    return jsonify({"success": success, "is_clicking": autoclicker.is_clicking})


@app.route("/api/stop", methods=["POST"])
def stop_clicking():
    """Остановка автокликера"""
    success = autoclicker.stop_clicking()
    return jsonify({"success": success, "is_clicking": autoclicker.is_clicking})


@app.route("/api/settings", methods=["GET", "POST"])
def handle_settings():
    """Получение и обновление настроек"""
    if request.method == "GET":
        return jsonify(autoclicker.settings)

    elif request.method == "POST":
        new_settings = request.json
        autoclicker.update_settings(new_settings)
        return jsonify({"success": True, "settings": autoclicker.settings})


@app.route("/api/position")
def get_mouse_position():
    """Получение текущей позиции мыши"""
    position = autoclicker.get_current_position()
    return jsonify(position)


@app.route("/api/save_settings", methods=["POST"])
def save_settings():
    """Сохранение настроек"""
    success = autoclicker.save_settings()
    return jsonify({"success": success})


@app.route("/api/load_settings", methods=["POST"])
def load_settings():
    """Загрузка настроек"""
    success = autoclicker.load_settings()
    return jsonify({"success": success, "settings": autoclicker.settings})


def open_browser():
    """Открыть браузер через 1.5 секунды после запуска сервера"""
    time.sleep(1.5)
    webbrowser.open("http://localhost:5000")


def hide_console():
    """Скрыть консольное окно на Windows"""
    if sys.platform == "win32":
        try:
            import ctypes

            ctypes.windll.user32.ShowWindow(
                ctypes.windll.kernel32.GetConsoleWindow(), 6
            )  # SW_MINIMIZE
        except Exception:
            pass


if __name__ == "__main__":
    print("🚀 Запуск AutoClicker Web...")
    print("Горячие клавиши:")
    print(f"  Запуск: {autoclicker.settings['start_hotkey'].upper()}")
    print(f"  Остановка: {autoclicker.settings['stop_hotkey'].upper()}")
    print("\n🌐 Веб-интерфейс откроется автоматически...")
    print("💡 Для остановки сервера нажмите Ctrl+C в этом окне")

    # Запуск браузера в отдельном потоке
    browser_thread = threading.Thread(target=open_browser, daemon=True)
    browser_thread.start()

    # Минимизация консоли через 2 секунды
    hide_thread = threading.Thread(
        target=lambda: (time.sleep(2), hide_console()), daemon=True
    )
    hide_thread.start()

    # Запуск Flask приложения
    app.run(debug=False, host="localhost", port=5000, use_reloader=False)
