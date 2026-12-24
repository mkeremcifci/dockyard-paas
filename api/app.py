import os
import socket
from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/info")
def info():
    return {"service": "api", "hostname": socket.gethostname()}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="127.0.0.1", port=port)
    print(f"API service is running on http://127.0.0.1:{port}")
    