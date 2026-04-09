from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import json
import os
from datetime import datetime

# IMPORTANTE: caminho do arquivo no Vercel
ARQUIVO_DADOS = "/tmp/dados.json"

# ========== MODELOS ==========
class Produto(BaseModel):
    id: Optional[int] = None
    nome: str
    preco: float
    estoque: int

class Cliente(BaseModel):
    id: Optional[int] = None
    nome: str
    telefone: str = ""
    limite: float = 0
    divida: float = 0

class ItemVenda(BaseModel):
    produto_id: int
    nome: str
    preco: float
    quantidade: int

class Venda(BaseModel):
    cliente_id: Optional[int] = None
    itens: List[ItemVenda]
    tipo: str

class Pagamento(BaseModel):
    cliente_id: int
    valor: float

# ========== FUNÇÕES ==========
def ler_dados():
    if not os.path.exists(ARQUIVO_DADOS):
        dados_iniciais = {"produtos": [], "clientes": [], "vendas": []}
        salvar_dados(dados_iniciais)
        return dados_iniciais

    with open(ARQUIVO_DADOS, "r") as f:
        return json.load(f)

def salvar_dados(dados):
    with open(ARQUIVO_DADOS, "w") as f:
        json.dump(dados, f)

# ========== APP ==========
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# TESTE
@app.get("/")
def home():
    return {"mensagem": "API funcionando 🚀"}

# =========================
# (COLE TODAS AS SUAS ROTAS AQUI - sem alterar)
# =========================