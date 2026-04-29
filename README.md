# Importar Fotos — Webhooks LGPD

Servidor de webhooks obrigatórios para conformidade com a LGPD na NuvemShop.

## Endpoints

| Método | URL | Descrição |
|--------|-----|-----------|
| GET | `/` | Health check |
| POST | `/store/redact` | Deletar dados da loja |
| POST | `/customers/redact` | Deletar dados de cliente |
| POST | `/customers/data_request` | Solicitação de dados de cliente |

## Deploy no Render.com

1. Crie uma conta em https://render.com
2. Clique em **New → Web Service**
3. Conecte o repositório GitHub com esses arquivos
4. Configure:
   - **Name:** importar-fotos-webhooks
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
5. Clique em **Create Web Service**

Após o deploy, suas URLs serão:
- https://importar-fotos-webhooks.onrender.com/store/redact
- https://importar-fotos-webhooks.onrender.com/customers/redact
- https://importar-fotos-webhooks.onrender.com/customers/data_request
