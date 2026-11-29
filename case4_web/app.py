import html
import os
import sqlite3
from pathlib import Path
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

ROOT = Path(__file__).resolve().parent


def connect():
    connection_string = os.getenv('TOUR_SQLSERVER')
    if connection_string:
        from mssql_python import connect as sql_connect
        return sql_connect(connection_string)
    db = sqlite3.connect(os.getenv('TOUR_SQLITE', str(ROOT / 'tours.db')))
    db.execute('CREATE TABLE IF NOT EXISTS tours (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, destination TEXT NOT NULL, price INTEGER NOT NULL CHECK (price >= 0))')
    return db


def render(message=''):
    db = connect()
    try:
        tours = db.cursor().execute('SELECT id, title, destination, price FROM tours ORDER BY id DESC').fetchall()
    finally:
        db.close()
    rows = ''.join(f'<tr><td>{html.escape(str(row[1]))}</td><td>{html.escape(str(row[2]))}</td><td>{row[3]} ₽</td></tr>' for row in tours)
    return f'''<!doctype html><html lang="ru"><meta charset="utf-8"><title>Каталог туров</title>
<style>body{{font:16px Arial;max-width:760px;margin:3em auto;padding:0 1em}} input,button{{padding:.5em;margin:.3em}} table{{border-collapse:collapse;width:100%}}td,th{{padding:.6em;border-bottom:1px solid #ccc;text-align:left}} .message{{color:#a33}}</style>
<h1>Каталог туров</h1><p>Добавьте тур, чтобы он появился в таблице.</p><p class="message">{html.escape(message)}</p>
<form method="post"><input name="title" placeholder="Название тура" maxlength="150" required><input name="destination" placeholder="Направление" maxlength="100" required><input name="price" type="number" min="0" max="999999999" placeholder="Цена, ₽" required><button>Добавить</button></form>
<table><thead><tr><th>Тур</th><th>Направление</th><th>Цена</th></tr></thead><tbody>{rows}</tbody></table></html>'''.encode('utf-8')


def application(environ, start_response):
    if environ.get('PATH_INFO', '/') != '/':
        start_response('404 Not Found', [('Content-Type', 'text/plain; charset=utf-8')])
        return ['Страница не найдена'.encode()]
    message = ''
    if environ['REQUEST_METHOD'] == 'POST':
        try:
            length = int(environ.get('CONTENT_LENGTH') or 0)
            if length > 4096:
                raise ValueError('Слишком длинные данные')
            form = parse_qs(environ['wsgi.input'].read(length).decode('utf-8'))
            title, destination = form.get('title', [''])[0].strip(), form.get('destination', [''])[0].strip()
            price = int(form.get('price', [''])[0])
            if not title or not destination or len(title) > 150 or len(destination) > 100 or not 0 <= price <= 999999999:
                raise ValueError('Проверьте название, направление и цену')
            db = connect()
            try:
                db.cursor().execute('INSERT INTO tours (title, destination, price) VALUES (?, ?, ?)', (title, destination, price))
                db.commit()
            finally:
                db.close()
            start_response('303 See Other', [('Location', '/')])
            return [b'']
        except (ValueError, UnicodeDecodeError):
            message = 'Проверьте название, направление и цену.'
    body = render(message)
    start_response('200 OK', [('Content-Type', 'text/html; charset=utf-8'), ('Content-Length', str(len(body)))])
    return [body]


if __name__ == '__main__':
    port = int(os.getenv('HTTP_PLATFORM_PORT', os.getenv('PORT', '8000')))
    with make_server('127.0.0.1', port, application) as server:
        print(f'Каталог доступен: http://127.0.0.1:{port}', flush=True)
        server.serve_forever()
