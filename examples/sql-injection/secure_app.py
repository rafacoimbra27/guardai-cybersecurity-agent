"""Versão CORRIGIDA do exemplo fictício de laboratório usando consulta parametrizada.

Usa SQLite em memória com dados fictícios, sem dependências externas.
O placeholder `?` separa a estrutura do comando SQL dos dados informados,
evitando que a entrada do usuário altere a lógica da consulta.
"""

import sqlite3


def criar_banco_ficticio():
    """Cria um banco SQLite em memória apenas com dados fictícios de laboratório."""
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL,
            role TEXT NOT NULL,
            department TEXT NOT NULL
        )
        """
    )
    usuarios_ficticios = [
        ("ana.silva", "analyst", "blue-team"),
        ("bruno.costa", "viewer", "infra"),
        ("carla.mendes", "admin", "cloud"),
    ]
    cursor.executemany(
        "INSERT INTO users (username, role, department) VALUES (?, ?, ?)",
        usuarios_ficticios,
    )
    conn.commit()
    return conn


def buscar_usuario_seguro(conn, username):
    """Consulta SEGURA: usa placeholder parametrizado (?) para tratar entrada como dado."""
    cursor = conn.cursor()
    query = "SELECT id, username, role, department FROM users WHERE username = ?"
    print(f"[SQL parametrizado] {query} | params=({username!r},)")
    cursor.execute(query, (username,))
    return cursor.fetchall()


def main():
    conn = criar_banco_ficticio()
    try:
        print("=== Consulta normal (fictícia) ===")
        print(buscar_usuario_seguro(conn, "ana.silva"))

        print("\n=== Simulação da mesma entrada de teste em laboratório ===")
        entrada_teste = "' OR '1'='1"
        print(buscar_usuario_seguro(conn, entrada_teste))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
