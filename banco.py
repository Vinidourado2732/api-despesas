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
        conn.row_factory = sqlite3.Row
        
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM despesas")
        return [dict(row) for row in cursor.fetchall()] 

def buscar(id: int):
    with sqlite3.connect("despesas.db") as conn:
        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("SELECT * FROM despesas WHERE id = ?", (id,))
        registro = cursor.fetchone()

        if registro is None:
            return False

        return dict(registro)

def apagar(id: int):
    with sqlite3.connect("despesas.db") as conn:
        cursor = conn.cursor()

        cursor.execute("DELETE FROM despesas WHERE id = ?", (id,))
        conn.commit()

        registro = cursor.rowcount

        if registro == 0:
            return False

        return True

def atualizar(id: int, descricao: str, valor: float, data: str,  categoria: str):
    with sqlite3.connect("despesas.db") as conn:
        cursor = conn.cursor()

        cursor.execute(
            """
            UPDATE despesas
            SET descricao = ?, valor = ?, data = ?, categoria = ? WHERE id = ?
            """, 
            (descricao, valor, data, categoria, id))
        conn.commit()

        return cursor.rowcount > 0