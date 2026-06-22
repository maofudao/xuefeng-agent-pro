#!/usr/bin/env python3
"""雪峰Agent Pro — 桌面应用入口"""
import os
import sys
import socket
import threading
import time

def get_base_path():
    if getattr(sys, 'frozen', False):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))

BASE_PATH = get_base_path()
sys.path.insert(0, BASE_PATH)

def show_error(msg):
    try:
        import ctypes
        ctypes.windll.user32.MessageBoxW(0, msg, '雪峰Agent Pro', 0x10)
    except Exception:
        print(msg)

def wait_for_server(host='127.0.0.1', port=8765, timeout=15):
    start = time.time()
    while time.time() - start < timeout:
        try:
            with socket.create_connection((host, port), timeout=1):
                return True
        except OSError:
            time.sleep(0.1)
    return False

def find_available_port(start=8765, end=8770):
    for port in range(start, end + 1):
        try:
            with socket.create_connection(('127.0.0.1', port), timeout=0.5):
                continue
        except OSError:
            return port
    return start

def main():
    try:
        import server

        port = find_available_port()
        if port != 8765:
            pass

        server.HERE = BASE_PATH
        server.DB_PATH = os.path.join(BASE_PATH, 'admission_clean.db')
        server.GZ_PATH = os.path.join(BASE_PATH, 'admission_clean.db.gz')
        server.decompress_db()
        server.reload_html()

        def start_server():
            from http.server import HTTPServer
            httpd = HTTPServer(('127.0.0.1', port), server.Handler)
            httpd.serve_forever()

        server_thread = threading.Thread(target=start_server, daemon=True)
        server_thread.start()

        if not wait_for_server(port=port):
            show_error(f'服务器启动超时，请检查端口 {port} 是否被占用。\n\n请关闭占用端口的程序后重试。')
            sys.exit(1)

        import webview
        window = webview.create_window(
            title='雪峰Agent Pro — 高考志愿填报顾问',
            url=f'http://127.0.0.1:{port}/',
            width=1200,
            height=800,
            min_size=(800, 600),
            resizable=True,
            text_select=True,
        )
        webview.start(debug=False)

    except Exception as e:
        show_error(f'启动失败: {e}\n\n请尝试：\n1. 以管理员身份运行\n2. 检查端口是否被占用\n3. 重新安装应用')
        sys.exit(1)

if __name__ == '__main__':
    main()
