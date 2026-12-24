from fastapi import FastAPI, HTTPException
from banco import criar_tabela, inserir, listar, buscar, apagar, atualizar
from pydantic import BaseModel, Field

criar_tabela()

class Despesa(BaseModel):
    descricao: str = Field(min_length=1)
    valor: float = Field(gt=0)
    data: str
    categoria: str

app = FastAPI()

@app.post("/despesas")
async def criar_despesa(despesa: Despesa):
    id = inserir(despesa.descricao, despesa.valor, despesa.data, despesa.categoria)
    return {"id": id}

@app.get("/despesas")
def listar_despesas():
    return listar()

@app.get("/despesas/{id}")
def ler_despesa(id: int):
    despesa = buscar(id)

    if despesa:
        return {
            "mensagem": "despesa encontrada",
            "dados": despesa
        }
    else:
       raise HTTPException(status_code=404, detail="despesa não encontrada")

@app.delete("/despesas/{id}")
def apagar_despesa(id: int):
    if apagar(id):
        return {
            "mensagem": "despesa apagada"
        }
    else:
        raise HTTPException(status_code=404, detail="despesa não encontrada")

@app.put("/despesas/{id}")
def atualizar_despesa(id: int, despesa: Despesa):
    
    if atualizar(
        id, despesa.descricao, despesa.valor, despesa.data, despesa.categoria
    ):
        return {
            "mensagem": "despesa atualizada",
            "dados": {"id": id, **despesa.model_dump()}
        }
    raise HTTPException(status_code=404, detail="despesa não encontrada")

@app.get("/health")
def health():
    return {"status": "ok"}