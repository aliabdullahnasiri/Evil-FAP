import os
import sys

import requests


def main():
    PROTOCOL: str = "http"
    LHOST: str = "127.0.0.1"
    LPORT: int = 8000

    REQUEST_URI = os.environ.get("REQUEST_URI", "/")
    REQUEST_METHOD = os.environ.get("REQUEST_METHOD", "GET").upper()
    CONTENT_LENGTH = os.environ.get("CONTENT_LENGTH")

    URL = f"{PROTOCOL}://{LHOST}:{LPORT}{REQUEST_URI}"

    request_data = None
    if REQUEST_METHOD in ("POST", "PUT", "PATCH"):
        if CONTENT_LENGTH:
            request_data = sys.stdin.buffer.read(int(CONTENT_LENGTH))
        else:
            request_data = sys.stdin.buffer.read()

    resp = requests.request(
        method=REQUEST_METHOD,
        url=URL,
        data=request_data,
        stream=True,
        allow_redirects=False,
    )

    sys.stdout.write(f"Status: {resp.status_code}\r\n")

    for h, v in resp.headers.items():
        if h.lower() in ("content-type", "content-length", "set-cookie", "location"):
            sys.stdout.write(f"{h}: {v}\r\n")

    sys.stdout.write("\r\n")
    sys.stdout.flush()

    for chunk in resp.iter_content(chunk_size=8192):
        if chunk:
            sys.stdout.buffer.write(chunk)
            sys.stdout.buffer.flush()


if __name__ == "__main__":
    main()
