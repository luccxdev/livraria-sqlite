import sqlite3

conexao = sqlite3.connect('livraria.db')
cursor = conexao.cursor()

# Etapa 3: Criar a Tabela Livros
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Livros (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL UNIQUE,
        autor TEXT,
        ano INTEGER,
        genero TEXT,
        disponivel INTEGER
    );
""")

conexao.close()
