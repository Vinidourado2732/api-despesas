from fastapi import FastAPI
from banco import criar_tabela, inserir, listar
from pydantic import BaseModel

criar_tabela()

class Despesa(BaseModel):
    descricao: str
    valor: float
    data: str
    categoria: str

app = FastAPI()

@app.post("/despesas")
async def criar_despesa(despesa: Despesa):
    id = inserir(despesa.descricao, despesa.valor, despesa.data, despesa.categoria)
    return {"id": id}

@app.get("/despesas")
def listar_despesas():
    registro = listar()
    resultado = []
    for item in registro:
        resultado.append({
            "id": item[0],
            "descricao": item[1],
            "valor": item[2],
            "data": item[3],
            "categoria": item[4]
        })
    return resultado


@app.get("/health")
def health():
    return {"status": "ok"}