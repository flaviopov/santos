from fastapi import FastAPI
from datetime import datetime, timedelta
import json
import os

app = FastAPI()

LICENSE_FILE = "licenses.json"

# Criar licença automática (30 dias)
def criar_licenca():
    expira = datetime.utcnow() + timedelta(days=30)
    return {
        "key": "RIDERPRO-30DIAS-2026",
        "expires": expira.isoformat()
    }

# Criar arquivo se não existir
if not os.path.exists(LICENSE_FILE):
    with open(LICENSE_FILE, "w") as f:
        json.dump(criar_licenca(), f)

@app.get("/")
def home():
    return {"status": "Rider Pro License Server Online"}

@app.get("/validate")
def validar_licenca(key: str):
    with open(LICENSE_FILE, "r") as f:
        licenca = json.load(f)

    if key != licenca["key"]:
        return {"valid": False, "reason": "KEY_INVALIDA"}

    expira = datetime.fromisoformat(licenca["expires"])
    if datetime.utcnow() > expira:
        return {"valid": False, "reason": "LICENCA_EXPIRADA"}

    return {
        "valid": True,
        "expires": licenca["expires"]
    }
