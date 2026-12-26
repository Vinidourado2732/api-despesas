# \# Api de controle de despesas



API REST simples feita com FastAPI e sqlite3 para gerenciamento de despesas pessoais



\# Como rodar o projeto



Execute os 4 comandos no terminal:



1. \*\*criar o ambiente virtual\*\*

&#x20;  ```bash

&#x20;  python -m venv .venv



2\. \*\*ativar o ambiente virtual\*\*

&#x20; Linux/macOS: source .venv/bin/activate

&#x20; Windows: .venv\\Scripts\\activate



3\. \*\*instale as dependências\*\*

&#x20; pip install -r requirements.txt



4\. \*\*ativar o servidor\*\*

&#x20; uvicorn main:app --reload



Lista de Endpoints:



GET /health — Verifica se a API está online.

POST /despesas — Cadastra uma nova despesa.

GET /despesas — Lista todas as despesas cadastradas.

GET /despesas/{id} — Busca uma despesa específica pelo ID.

PUT /despesas/{id} — Atualiza os dados de uma despesa existente.

DELETE /despesas/{id} — Remove uma despesa pelo ID.



Exemplo de resposta de GET /despesas:



\[

&#x20; {

&#x20;   "id": 4,

&#x20;   "descricao": "mercado",

&#x20;   "valor": 500,

&#x20;   "data": "2026/12/25",

&#x20;   "categoria": "gastos"

&#x20; }

]



Para testar no navegador: abra http://127.0.0.1:8000/docs



Lista de erros: 



404 quando o id não existe.

422 quando valor <= 0 ou descrição vazia.



