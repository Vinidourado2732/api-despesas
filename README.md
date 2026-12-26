# \# Api de controle de despesas



API REST simples feita com FastAPI e sqlite3 para gerenciamento de despesas pessoais.



\## Como rodar o projeto



Execute os 4 passos abaixo no terminal:



1\. \*\*Criar o ambiente virtual\*\*

```bash

python -m venv .venv

```



2\. \*\*Ativar o ambiente virtual\*\*

\* \*\*Linux/macOS:\*\*

```bash

source .venv/bin/activate

```

\* \*\*Windows:\*\*

```bash

.venv\\Scripts\\activate

```



3\. \*\*Instalar as dependências\*\*

```bash

pip install -r requirements.txt

```



4\. \*\*Ativar o servidor\*\*

```bash

uvicorn main:app --reload

```



\---



\## Lista de Endpoints



\* `GET /health` — Verifica se a API está online.

\* `POST /despesas` — Cadastra uma nova despesa.

\* `GET /despesas` — Lista todas as despesas cadastradas.

\* `GET /despesas/{id}` — Busca uma despesa específica pelo ID.

\* `PUT /despesas/{id}` — Atualiza os dados de uma despesa existente.

\* `DELETE /despesas/{id}` — Remove uma despesa pelo ID.



\### Exemplo de resposta (`GET /despesas`)



```json

\[

&#x20; {

&#x20;   "id": 4,

&#x20;   "descricao": "mercado",

&#x20;   "valor": 500,

&#x20;   "data": "2026/12/25",

&#x20;   "categoria": "gastos"

&#x20; }

]

```



\## Como testar



Com o servidor rodando, abra a documentação no navegador: \[http://127.0.0.1:8000/docs]



\## Lista de Erros



\* `404` — Quando o ID informado não existe.

\* `422` — Quando o valor é menor ou igual a 0 (`<= 0`) ou a descrição está vazia.

