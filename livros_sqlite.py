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

# Atualizando a disponibilidade de um livro (vou escolher "Startup dos Sonhos")
livro_para_atualizar = "Startup dos Sonhos"

# Troca o livro para indisponível (de 1 pra 0)
cursor.execute("UPDATE Livros SET disponivel = 0 WHERE titulo = ?", (livro_para_atualizar,))
conexao.commit()

# Mostra como ficou esse livro agora
print("\nAgora o livro 'Startup dos Sonhos' ficou assim:")
cursor.execute("SELECT * FROM Livros WHERE titulo = ?", (livro_para_atualizar,))
print(cursor.fetchone())

#Ordenar livros pelo ano, do mais novo para o mais velho
print("\nAqui estão os livros mais novos primeiro:")
cursor.execute("SELECT titulo, ano FROM Livros ORDER BY ano DESC")
lista_livros = cursor.fetchall()

for livro in lista_livros:
    print(livro)

# Apagar livros antigos (antes de 2020)
print("\nVou apagar os livros que foram publicados antes de 2020...")
cursor.execute("DELETE FROM Livros WHERE ano < 2020;")
conexao.commit()  # Salvei essa mudança no banco!

print("Agora esses são os livros que sobraram:")
cursor.execute("SELECT * FROM Livros;")
lista = cursor.fetchall()
for livro in lista:
    print(livro)

# Criar a tabela Usuario
cursor.execute("""
    CREATE TABLE IF NOT EXISTS Usuario (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT
    );
""")

print("\nTabela Usuario criada com sucesso!")

# Etapa 10: Alterar tabela Usuario para adicionar a coluna idade
try:
    cursor.execute("ALTER TABLE Usuario ADD COLUMN idade INTEGER;")
    print("\nColuna 'idade' adicionada na tabela Usuario")
except sqlite3.OperationalError as erro:
    # Se a coluna já existir, ignoro o erro pra não dar problema
    if "duplicate column name: idade" not in str(erro):
        raise erro

# Etapa 11: Inserir 5 usuários com nomes engraçados e idades
usuarios = [
    ('Zé Mané', 21),
    ('Chico Bruto', 35),
    ('Maria Mole', 18),
    ('Tião Fubá', 40),
    ('Lulu da Esquina', 29)
]

cursor.executemany("""
    INSERT INTO Usuario (nome, idade)
    VALUES (?, ?);
""", usuarios)

conexao.commit()
print("\n--- 5 usuários engraçados inseridos ---")

# Mostrar os usuários para conferir
cursor.execute("SELECT * FROM Usuario;")
for usuario in cursor.fetchall():
    print(usuario)


conexao.close()



