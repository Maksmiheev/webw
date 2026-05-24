from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        path = urlparse(self.path).path

        if path == '/' or path == '/contacts':
            self.send_contacts_page()
        else:
            self.send_404()

    def do_POST(self):
        if urlparse(self.path).path == '/contacts':
            length = int(self.headers.get('Content-Length', 0))
            data = self.rfile.read(length).decode('utf-8')
            print("Получены данные:", data)
        self.send_contacts_page()

    def send_contacts_page(self):
        """Отправляет HTML страницу контактов (встроенная)"""
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()

        html = '''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>Контакты</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0-alpha1/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
    <div class="container mt-5">
        <h1>Контакты</h1>
        <form method="POST" action="/contacts">
            <div class="mb-3">
                <label for="name" class="form-label">Имя</label>
                <input type="text" class="form-control" id="name" name="name">
            </div>
            <div class="mb-3">
                <label for="email" class="form-label">Email</label>
                <input type="email" class="form-control" id="email" name="email">
            </div>
            <div class="mb-3">
                <label for="message" class="form-label">Сообщение</label>
                <textarea class="form-control" id="message" name="message" rows="3"></textarea>
            </div>
            <button type="submit" class="btn btn-primary">Отправить</button>
        </form>
    </div>
</body>
</html>'''

        self.wfile.write(html.encode('utf-8'))

    def send_404(self):
        self.send_response(404)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write("<h1>404 - Страница не найдена</h1>".encode('utf-8'))


if __name__ == '__main__':
    port = 8000
    server = HTTPServer(('', port), Handler)
    print(f"Сервер запущен на http://localhost:{port}")
    print("Страница контактов: http://localhost:8000/contacts")
    server.serve_forever()