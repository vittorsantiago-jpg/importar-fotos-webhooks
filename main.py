from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from datetime import datetime
import os, httpx

app = FastAPI(title="Importar Fotos - Webhooks LGPD")

APP_ID     = os.getenv("APP_ID", "30730")
APP_SECRET = os.getenv("APP_SECRET", "")

@app.get("/")
def health():
    return {"status": "ok", "app": "Importar Fotos - NuvemShop"}

@app.get("/callback")
async def oauth_callback(request: Request):
    code     = request.query_params.get("code")
    store_id = request.query_params.get("store_id") or request.query_params.get("user_id")

    if not code:
        return HTMLResponse("<h2>Erro: código de autorização não encontrado.</h2>", status_code=400)

    async with httpx.AsyncClient() as client:
        resp = await client.post(
            "https://www.nuvemshop.com.br/apps/authorize/token",
            data={
                "client_id":     APP_ID,
                "client_secret": APP_SECRET,
                "grant_type":    "authorization_code",
                "code":          code,
            }
        )

    if resp.status_code != 200:
        return HTMLResponse(f"<h2>Erro ao obter token: {resp.text}</h2>", status_code=400)

    token_data   = resp.json()
    access_token = token_data.get("access_token")
    user_id      = token_data.get("user_id") or store_id

    print(f"[{datetime.now()}] App instalado! store_id: {user_id} | token: {access_token}")

    return HTMLResponse(f"""
    <html>
    <head><style>
        body {{ font-family: sans-serif; max-width: 600px; margin: 60px auto; padding: 20px; }}
        .box {{ background: #f0fdf4; border: 1px solid #86efac; border-radius: 8px; padding: 20px; margin: 20px 0; }}
        code {{ background: #f1f5f9; padding: 4px 8px; border-radius: 4px; word-break: break-all; font-size: 14px; }}
        h2 {{ color: #16a34a; }}
    </style></head>
    <body>
        <h2>App instalado com sucesso!</h2>
        <p><strong>Store ID:</strong> <code>{user_id}</code></p>
        <div class="box">
            <p><strong>Access Token:</strong></p>
            <code>{access_token}</code>
        </div>
        <p>Copie e salve o token acima - ele nao sera exibido novamente.</p>
    </body>
    </html>
    """)

@app.post("/store/redact")
async def store_redact(request: Request):
    data = await request.json()
    print(f"[{datetime.now()}] store/redact - store_id: {data.get('store_id')}")
    return {"status": "ok"}

@app.post("/customers/redact")
async def customers_redact(request: Request):
    data = await request.json()
    customer = data.get("customer", {})
    print(f"[{datetime.now()}] customers/redact - store_id: {data.get('store_id')} | customer_id: {customer.get('id')}")
    return {"status": "ok"}

@app.post("/customers/data_request")
async def customers_data_request(request: Request):
    data = await request.json()
    customer = data.get("customer", {})
    print(f"[{datetime.now()}] customers/data_request - store_id: {data.get('store_id')} | customer_id: {customer.get('id')}")
    return {"status": "ok"}
