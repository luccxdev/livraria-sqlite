import sqlite3

# Conecta ao banco
conexao = sqlite3.connect('livraria.db')
cursor = conexao.cursor()

# Criação da tabela Livros
cursor.execute("""
CREATE TABLE IF NOT EXISTS Livros (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL UNIQUE,
    autor TEXT,
    ano INTEGER,
    genero TEXT,
    disponivel INTEGER
)
""")

# Lista com 5 livros
livros = [
    ("Startup dos Sonhos", "Lucas Menezes", 2021, "Empreendedorismo", 1),
    ("O Código da Amizade", "Ana Ribeiro", 2019, "Romance", 1),
    ("Jogador do Futuro", "Mateus Silva", 2024, "Ficção Científica", 1),
    ("Aventuras Urbanas", "Bruna Costa", 2022, "Aventura", 0),
    ("O Guia Geek", "Fernando Pires", 2018, "Tecnologia", 1)
]


# Insere os livros na tabela
for livro in livros:
    cursor.execute(
        "INSERT OR REPLACE INTO Livros (titulo, autor, ano, genero, disponivel) VALUES (?, ?, ?, ?, ?)",
        livro
    )

conexao.commit()

# Consultando e mostrando só os livros que estão disponíveis
print("\nLivros disponíveis (disponivel = 1):")
cursor.execute("SELECT * FROM Livros WHERE disponivel = 1")
for livro in cursor.fetchall():
    print(livro)
    
conexao.close()



