"""
Service C — Application Registration
Каркас: реализуйте метод POST /applications по карточке.
"""
from fastapi import FastAPI

app = FastAPI(title="Applications Service", version="0.1.0")


@app.get("/healthz")
def healthz():
    return {"status": "ok", "service": "applications"}


@app.get("/openapi.json")
def get_openapi():
    return app.openapi()


@app.post("/applications")
def create_application():
    """
    TODO: реализуйте по карточке команды C.
    """
    pass
