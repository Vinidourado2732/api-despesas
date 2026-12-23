import sqlite3
from fastapi import FastAPI, HTTPException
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

@app.get("/despesas/{id}")
def ler_despesa(id: int):
    registro = listar()

    for item in registro:
        if item[0] == id:
            return {
                "id": item[0],
                "descricao": item[1],
                "valor": item[2],
                "data": item[3],
                "categoria": item[4]
            }
    raise HTTPException(status_code=404, detail="id não encontrado")

@app.delete("/despesas/{id}")
def apagar_despesa(id: int):
    with sqlite3.connect("despesas.db") as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM despesas WHERE id = ?", (id,))
        conn.commit()

        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="id não encontrado")
    return {"message": "despesa apagada"}

@app.get("/health")
def health():
    return {"status": "ok"}