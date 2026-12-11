"""Starts F-1 Compass and opens it in the browser.

The "Start F-1 Compass" files run this for you. You can also run it yourself with any Python
that has the packages from requirements.txt:   python launch.py
"""

import os
import socket
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

HERE = Path(__file__).resolve().parent


def free_port(start: int = 8501) -> int:
    """8501, or the next free port if another app (an older copy, say) is using it."""
    for port in range(start, start + 20):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", port)) != 0:
                return port
    return start


def main() -> int:
    for var in ("SSL_CERT_FILE", "SSL_CERT_DIR", "REQUESTS_CA_BUNDLE", "CURL_CA_BUNDLE"):
        if os.environ.get(var) is not None and not Path(os.environ[var]).exists():
            print(f"Ignoring {var}: it points to a file that doesn't exist ({os.environ.pop(var)}).")
    port = free_port()
    url = f"http://localhost:{port}"
    app = subprocess.Popen([sys.executable, "-m", "streamlit", "run", str(HERE / "streamlit_app.py"),
                            "--server.port", str(port), "--server.headless", "true",
                            "--browser.gatherUsageStats", "false", "--server.fileWatcherType", "none"],
                           cwd=HERE)
    for _ in range(120):                       # wait until the app answers, then open the browser
        if app.poll() is not None:
            print("\nF-1 Compass stopped before it started. See the messages above.")
            return 1
        try:
            if urllib.request.urlopen(f"{url}/_stcore/health", timeout=1).read() == b"ok":
                break
        except OSError:
            time.sleep(1)
    print(f"\n  F-1 Compass is running at {url}\n  Keep this window open while you use it. Close it to stop.\n")
    webbrowser.open(url)
    try:
        return app.wait()
    except KeyboardInterrupt:
        app.terminate()
        return 0


if __name__ == "__main__":
    sys.exit(main())
