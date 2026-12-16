"""Démarrage local idempotent, sans clés dans la ligne de commande."""
import json
import os
import shutil
import socket
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
sys.path.insert(0, str(ROOT))

from maintai.config import get_settings


def listening(port):
    with socket.socket() as sock:
        return sock.connect_ex(("127.0.0.1", port)) == 0


def main():
    import httpx

    settings = get_settings()
    if not settings.api_key or not settings.admin_key or settings.api_key == settings.admin_key:
        raise SystemExit("Configurer deux clés distinctes dans .env.")
    logs = ROOT / "logs"
    logs.mkdir(exist_ok=True)
    services = [
        (11434, [shutil.which("ollama"), "serve"], "/api/tags"),
        (8000, [sys.executable, "-m", "uvicorn", "maintai.api.main:app", "--host", "127.0.0.1"], "/health"),
        (8501, [sys.executable, "-m", "streamlit", "run", "ui/app.py", "--server.address", "127.0.0.1",
                "--server.headless", "true", "--browser.gatherUsageStats", "false"], "/_stcore/health"),
    ]
    result = []
    for port, command, health in services:
        pid = None
        if not listening(port):
            with (logs / f"service-{port}.log").open("ab") as output:
                process = subprocess.Popen(command, cwd=ROOT, stdout=output, stderr=output,
                                           creationflags=subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0)
                pid = process.pid
        for _ in range(60):
            try:
                response = httpx.get(f"http://127.0.0.1:{port}{health}", timeout=2)
                response.raise_for_status()
                if port == 11434 and "models" not in response.json():
                    raise RuntimeError("Le port 11434 n'appartient pas à Ollama")
                if port == 8000 and "model_loaded" not in response.json():
                    raise RuntimeError("Le port 8000 n'appartient pas à MaintAI")
                break
            except (httpx.HTTPError, ValueError):
                time.sleep(1)
        else:
            raise SystemExit(f"Service {port} indisponible : consulter logs/service-{port}.log")
        result.append({"port": port, "pid_started": pid, "status": response.status_code})
    print(json.dumps(result))


if __name__ == "__main__":
    main()
