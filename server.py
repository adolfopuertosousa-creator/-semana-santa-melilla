#!/usr/bin/env python3
"""Servidor proxy simple para Semana Santa de Melilla.

Este servidor funciona como proxy para conectar con Ollama u otros servicios de IA.
Para desplegar en GitHub Pages, este archivo sirve como punto de entrada simple
para el sitio estático HTML.
"""

import http.server
import socketserver
import urllib.request
import json
import subprocess
import sys
import os

# Configuración del puerto
PORT = 8081

# URL de Ollama (opcional - para asistente IA)
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"

# Ngrok configuration - will be started if ngrok is available
NGROK_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ngrok", "ngrok.exe")


class SimpleHandler(http.server.SimpleHTTPRequestHandler):
    """Manejador de peticiones HTTP simple para archivos estáticos."""

    def do_GET(self):
        """Manejar peticiones GET para servir archivos estáticos."""
        # Servir el index.html como página principal
        if self.path == '/' or self.path == '/index.html':
            self.path = '/index.html'
        return super().do_GET()

    def do_POST(self):
        """Manejar peticiones POST para conectar con servicios de IA."""
        if self.path == '/api/chat':
            content_length = int(self.headers.get('Content-Length', 0))
            post_data = self.rfile.read(content_length)

            # Si Ollama está disponible, reenviar la petición
            req = urllib.request.Request(
                OLLAMA_URL,
                data=post_data,
                headers={'Content-Type': 'application/json'}
            )

            try:
                with urllib.request.urlopen(req) as response:
                    res_body = response.read()
                    self.send_response(200)
                    self.send_header('Content-Type', 'application/json')
                    self.send_header('Access-Control-Allow-Origin', '*')
                    self.end_headers()
                    self.wfile.write(res_body)
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                self.wfile.write(json.dumps({"error": str(e), "message": "Ollama no disponible"}).encode('utf-8'))
        else:
            self.send_error(404)


if __name__ == "__main__":
    # Permitir reutilizar la dirección del socket
    socketserver.TCPServer.allow_reuse_address = True

    print("="*60)
    print("🌟 Semana Santa de Melilla - Servidor Web")
    print("="*60)
    print(f"📟  Servidor activo en: http://localhost:{PORT}")
    print(f"🌐  Archivo principal: index.html")
    print()
    print("📋 Instrucciones para GitHub Pages:")
    print("   1. Crear un repositorio en GitHub")
    print("   2. Subir estos archivos (index.html, server.py, assets)")
    print("   3. Ir a Settings > Pages")
    print("   4. Seleccionar rama principal y carpeta /root")
    print("   5. Tu sitio estará disponible en https://<username>.github.io/<repo>")
    print()
    print("🔧 Para desarrollo local:")
    print(f"   - Abre tu navegador en http://localhost:{PORT}")
    print(f"   - Presiona Ctrl+C para detener el servidor")
    print("="*60 + "\n")

    with socketserver.TCPServer(("", PORT), SimpleHandler) as httpd:
        print(f"🖥️  Servidor puente activo en http://localhost:{PORT}")
        print(f"🌐  Accede desde cualquier dispositivo de tu red local.")
        print("💡 Presiona Ctrl+C para detener el servidor.")
        httpd.serve_forever()