#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor local para "La Galaxia de Luisana".
Sirve esta carpeta por HTTP para que el audio y todo funcione bien en Chrome
(abrir el HTML con doble clic / file:// bloquea la musica).

USO:
  - Doble clic en start-windows.bat   (Windows)
  - o en una terminal:  python server.py
Luego se abre solo en el navegador. Para detener: cierra la ventana o Ctrl+C.
"""
import http.server
import socketserver
import webbrowser
import threading
import os

ARCHIVO = "galaxia-luisana.html"
PUERTOS = range(8000, 8011)  # intenta del 8000 al 8010

# Trabajar siempre desde la carpeta de este archivo
os.chdir(os.path.dirname(os.path.abspath(__file__)))


class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # Evita que el navegador cachee versiones viejas mientras editas
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *args):
        pass  # silencio en consola


def main():
    for puerto in PUERTOS:
        try:
            httpd = socketserver.TCPServer(("", puerto), Handler)
        except OSError:
            continue  # puerto ocupado, prueba el siguiente
        url = f"http://localhost:{puerto}/{ARCHIVO}"
        print("=" * 52)
        print("  La Galaxia de Luisana esta lista")
        print(f"  Abre:  {url}")
        print("  Para detener el servidor: cierra esta ventana")
        print("=" * 52)
        threading.Timer(1.0, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServidor detenido.")
        finally:
            httpd.server_close()
        return
    print("No se pudo abrir ningun puerto (8000-8010). Cierra otros servidores e intenta de nuevo.")


if __name__ == "__main__":
    main()
