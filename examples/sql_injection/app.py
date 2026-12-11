"""Exemplo INTENCIONALMENTE vulnerável para estudo local de SQL Injection.

Use somente com o banco SQLite em memória criado aqui. Não conecte este
exemplo a serviços, bancos ou dados reais.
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
    # VULNERÁVEL: entrada do usuário é concatenada à sintaxe SQL.
    query = (
        "SELECT 1 FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    return connection.execute(query).fetchone() is not None


if __name__ == "__main__":
    db = create_demo_connection()
    try:
        print("Login legítimo:", authenticate(db, "admin", "senha-apenas-de-laboratorio"))
        print("Entrada manipulada:", authenticate(db, "admin' --", "senha-incorreta"))
    finally:
        db.close()
