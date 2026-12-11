"""Exemplo corrigido de login com consulta parametrizada.

O banco é SQLite em memória. O exemplo não abre servidor nem acessa a rede.
O armazenamento de senha permanece simplificado e não deve ser copiado para
um sistema real; o foco é demonstrar a correção de SQL Injection.
"""

import sqlite3


def create_demo_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(":memory:")
    connection.execute(
        "CREATE TABLE users (username TEXT NOT NULL, password TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        ("admin", "senha-apenas-de-laboratorio"),
    )
    return connection


def authenticate(
    connection: sqlite3.Connection,
    username: str,
    password: str,
) -> bool:
    # CORRIGIDO: valores são enviados separadamente da estrutura SQL.
    query = (
        "SELECT 1 FROM users "
        "WHERE username = ? AND password = ?"
    )
    return connection.execute(query, (username, password)).fetchone() is not None


if __name__ == "__main__":
    db = create_demo_connection()
    try:
        print("Login legítimo:", authenticate(db, "admin", "senha-apenas-de-laboratorio"))
        print("Entrada manipulada:", authenticate(db, "admin' --", "senha-incorreta"))
    finally:
        db.close()
