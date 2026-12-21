import sqlite3

def criar_tabela():
    with sqlite3.connect("despesas.db") as conn:
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS despesas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                descricao TEXT NOT NULL,
                valor REAL NOT NULL,
                data TEXT NOT NULL,
                categoria TEXT NOT NULL
            )

        """)

def inserir(descricao: str, valor: float, data: str, categoria: str):
    with sqlite3.connect("despesas.db") as conn:
        cursor = conn.cursor()

        cursor.execute(
        "INSERT INTO despesas(descricao, valor, data, categoria) VALUES(?, ?, ?, ?)", (descricao, valor, data, categoria)
        )

        conn.commit()
        return cursor.lastrowid

def listar():
    with sqlite3.connect("despesas.db") as conn:
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM despesas")
        return cursor.fetchall()

if __name__ == "__main__":
    criar_tabela()
    novo_id = inserir("Comprar the binding of isaac repentance", 48.64, '2026-12-26', "Desejos")
    novo_id2 = inserir("Terminar a tarefa do github", 0, '2026-12-26', "Tarefas")
    print(f"Despesa salva com ID: {novo_id} e {novo_id2}")
    print("Lista de despesas:", listar())
