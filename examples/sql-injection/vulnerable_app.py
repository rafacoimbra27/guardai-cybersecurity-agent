"""Exemplo FICTÍCIO de laboratório vulnerável a SQL Injection.

AVISO DE SEGURANÇA:
- Código exclusivamente educacional, usando dados fictícios em SQLite em memória.
- NÃO utilize este padrão (concatenação de strings em SQL) em sistemas reais.
- Execute apenas localmente, em ambiente de laboratório isolado.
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


def buscar_usuario_vulneravel(conn, username):
    """Consulta VULNERÁVEL: concatena a entrada diretamente na string SQL."""
    cursor = conn.cursor()
    # Falha intencional para estudo: entrada do usuário altera a estrutura da consulta.
    query = (
        "SELECT id, username, role, department "
        f"FROM users WHERE username = '{username}'"
    )
    print(f"[SQL montado] {query}")
    cursor.execute(query)
    return cursor.fetchall()


def main():
    conn = criar_banco_ficticio()
    try:
        print("=== Consulta normal (fictícia) ===")
        print(buscar_usuario_vulneravel(conn, "ana.silva"))

        print("\n=== Simulação de entrada maliciosa em laboratório ===")
        entrada_teste = "' OR '1'='1"
        print(buscar_usuario_vulneravel(conn, entrada_teste))
    finally:
        conn.close()


if __name__ == "__main__":
    main()
