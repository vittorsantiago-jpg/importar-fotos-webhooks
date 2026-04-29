from fastapi import FastAPI, Request
from datetime import datetime
import hashlib, hmac, os

app = FastAPI(title="Importar Fotos - Webhooks LGPD")

APP_SECRET = os.getenv("APP_SECRET", "")

def verify_hmac(body: bytes, signature: str) -> bool:
    if not APP_SECRET:
        return True
    expected = hmac.new(APP_SECRET.encode(), body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, signature)

@app.get("/")
def health():
    return {"status": "ok", "app": "Importar Fotos - NuvemShop"}

@app.post("/store/redact")
async def store_redact(request: Request):
    body = await request.body()
    data = await request.json()
    print(f"[{datetime.now()}] store/redact - store_id: {data.get('store_id')}")
    # Aqui você deletaria os dados da loja do seu banco, se tivesse
    return {"status": "ok"}

@app.post("/customers/redact")
async def customers_redact(request: Request):
    body = await request.body()
    data = await request.json()
    customer = data.get("customer", {})
    print(f"[{datetime.now()}] customers/redact - store_id: {data.get('store_id')} | customer_id: {customer.get('id')}")
    # Aqui você deletaria os dados do cliente do seu banco, se tivesse
    return {"status": "ok"}

@app.post("/customers/data_request")
async def customers_data_request(request: Request):
    body = await request.body()
    data = await request.json()
    customer = data.get("customer", {})
    print(f"[{datetime.now()}] customers/data_request - store_id: {data.get('store_id')} | customer_id: {customer.get('id')}")
    # Aqui você retornaria os dados do cliente ao lojista, se tivesse armazenado
    return {"status": "ok"}
