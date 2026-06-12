import psutil
from http.server import BaseHTTPRequestHandler, HTTPServer

def get_metrics():
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    # simple health scoring model
    system_health = 100 - ((cpu * 0.4) + (memory * 0.4) + (disk * 0.2))

    return f"""
cpu_usage {cpu}
memory_usage {memory}
disk_usage {disk}
system_health {system_health}
"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        metrics = get_metrics()

        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(metrics.encode())

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
