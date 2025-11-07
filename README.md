# 🍔 Restaurant Orders API

API REST simples feita com **abordagem API First**, usando **OpenAPI 3.0 + FastAPI**.  
Projeto criado como exemplo prático para demonstrar domínio em design e desenvolvimento de APIs.

---

## 🚀 Tecnologias
- FastAPI
- OpenAPI (Swagger)
- Postman (testes)
- Mockoon (mock inicial)
- Azure API Management (configuração simulada)

---

## 🧱 Arquitetura
Fluxo seguido:
1. **Design da API** via `openapi.yaml` (antes do código).
2. **Mock da API** criado pra validação inicial.
3. **Implementação real** com FastAPI.
4. **Testes** com Postman.
5. **Simulação de deploy** no Azure APIM.

---

## 🔑 Segurança
Autenticação via header `x-api-key`.

x-api-key: SECRET_KEY_123

---

## ▶️ Como rodar
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

---

Docs disponíveis em:
👉 http://127.0.0.1:8000/docs

---

🧪 Testes

Importa postman_collection.json no Postman.

---

☁️ Azure API Management (em desenvolvimento)

Importar openapi.yaml no APIM.

Criar 3 ambientes: DEV, UAT, PRD.

Definir policies de segurança, rate limit e transformação.

---

## 🚀 7. Rodar local e testar
```bash
pip install -r requirements.txt
uvicorn main:app --reload

```

Abre http://127.0.0.1:8000/docs