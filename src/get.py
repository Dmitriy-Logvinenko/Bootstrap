from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

hostName = "localhost"
serverPort = 8080


class MyServer(BaseHTTPRequestHandler):
    """Специальный класс, который отвечает за обработку входящих запросов от клиентов."""

    def do_GET(self):
        """Метод для обработки входящих GET-запросов."""
        base_path = Path(__file__).resolve().parent.parent

        # Если браузер запрашивает локальный CSS-файл, отдаем его со статусом 200 и типом text/css
        if self.path.endswith(".css"):
            css_path = base_path / self.path.lstrip("/")

            if css_path.exists():
                with open(css_path, "r", encoding="utf-8") as file:
                    css_content = file.read()
                self.send_response(200)
                self.send_header("Content-type", "text/css; charset=utf-8")
                self.end_headers()
                self.wfile.write(bytes(css_content, "utf-8"))
                return

        html_path = base_path / "contacts.html"

        # Читаем содержимое HTML-файла
        with open(html_path, "r", encoding="utf-8") as file:
            html_content = file.read()

        # Отправляем код ответа 200 (Успешно)
        self.send_response(200)
        # Указываем тип возвращаемых данных — HTML (с кодировкой UTF-8 для корректной кириллицы)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        # Отправляем тело ответа в виде байтов
        self.wfile.write(bytes(html_content, "utf-8"))


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Сервер запущен: http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Сервер остановлен.")
