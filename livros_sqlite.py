import sqlite3

# Conecta ao banco
def conectar_banco():
    return sqlite3.connect('livraria.db')

# 3 - Criar a tabela Livros
def criar_tabela_livros():
    banco = conectar_banco()
    cursor = banco.cursor()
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
    banco.commit()
    banco.close()

# 4 - Inserir 5 livros
def inserir_livros():
    livros = [
        ("Startup dos Sonhos", "Lucas Menezes", 2021, "Empreendedorismo", 1),
        ("O Código da Amizade", "Ana Ribeiro", 2019, "Romance", 1),
        ("Jogador do Futuro", "Mateus Silva", 2024, "Ficção Científica", 1),
        ("Aventuras Urbanas", "Bruna Costa", 2022, "Aventura", 0),
        ("O Guia Geek", "Fernando Pires", 2018, "Tecnologia", 1)
    ]
    banco = conectar_banco()
    cursor = banco.cursor()
    for livro in livros:
        cursor.execute("""
            INSERT OR REPLACE INTO Livros (titulo, autor, ano, genero, disponivel)
            VALUES (?, ?, ?, ?, ?)
        """, livro)
    banco.commit()
    banco.close()

# 5 - Consultar livros disponíveis
def consultar_livros_disponiveis():
    banco = conectar_banco()
    cursor = banco.cursor()
    print("\nLivros disponíveis (disponivel = 1):")
    cursor.execute("SELECT * FROM Livros WHERE disponivel = 1")
    for livro in cursor.fetchall():
        print(livro)
    banco.close()

# 6 - Atualizar disponibilidade de um livro
def atualizar_disponibilidade():
    banco = conectar_banco()
    cursor = banco.cursor()
    livro_para_atualizar = "Startup dos Sonhos"
    cursor.execute("UPDATE Livros SET disponivel = 0 WHERE titulo = ?", (livro_para_atualizar,))
    banco.commit()
    print("\nAgora o livro 'Startup dos Sonhos' ficou assim:")
    cursor.execute("SELECT * FROM Livros WHERE titulo = ?", (livro_para_atualizar,))
    print(cursor.fetchone())
    banco.close()

# 7 - Ordenar livros por ano (do mais novo para o mais velho)
def ordenar_livros_por_ano():
    banco = conectar_banco()
    cursor = banco.cursor()
    print("\nAqui estão os livros mais novos primeiro:")
    cursor.execute("SELECT titulo, ano FROM Livros ORDER BY ano DESC")
    for livro in cursor.fetchall():
        print(livro)
    banco.close()

# 8 - Apagar livros antigos (antes de 2020)
def apagar_livros_antigos():
    banco = conectar_banco()
    cursor = banco.cursor()
    print("\nVou apagar os livros que foram publicados antes de 2020...")
    cursor.execute("DELETE FROM Livros WHERE ano < 2020")
    banco.commit()
    print("Agora esses são os livros que sobraram:")
    cursor.execute("SELECT * FROM Livros")
    for livro in cursor.fetchall():
        print(livro)
    banco.close()

# 9 - Criar a tabela Usuario
def criar_tabela_usuario():
    banco = conectar_banco()
    cursor = banco.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Usuario (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT
        )
    """)
    banco.commit()
    banco.close()
    print("\nTabela Usuario criada com sucesso!")

# 10 - Alterar tabela Usuario para adicionar a coluna idade
def alterar_tabela_usuario():
    banco = conectar_banco()
    cursor = banco.cursor()
    try:
        cursor.execute("ALTER TABLE Usuario ADD COLUMN idade INTEGER")
        print("\nColuna 'idade' adicionada na tabela Usuario")
    except sqlite3.OperationalError as erro:
        if "duplicate column name: idade" not in str(erro):
            raise erro
    banco.commit()
    banco.close()

# 11 - Inserir 5 usuários
def inserir_usuarios():
    usuarios = [
        ('Zé', 21),
        ('Chico', 35),
        ('Maria', 18),
        ('Tião', 40),
        ('Lulu', 29)
    ]
    banco = conectar_banco()
    cursor = banco.cursor()
    cursor.executemany("""
        INSERT INTO Usuario (nome, idade)
        VALUES (?, ?)
    """, usuarios)
    banco.commit()
    print("\n--- 5 usuários engraçados inseridos ---")
    banco.close()

# Mostrar os usuários
def mostrar_usuarios():
    banco = conectar_banco()
    cursor = banco.cursor()
    print("\nUsuários cadastrados:")
    cursor.execute("SELECT * FROM Usuario")
    for usuario in cursor.fetchall():
        print(usuario)
    banco.close()

# 12 - Apagar a tabela Usuario
def apagar_tabela_usuario():
    banco = conectar_banco()
    cursor = banco.cursor()
    print("\nVou apagar a tabela Usuario agora...")
    cursor.execute("DROP TABLE IF EXISTS Usuario")
    banco.commit()
    print("--- Tabela Usuario deletada ---")
    banco.close()

# Função principal que executa todas as etapas
def main():
    criar_tabela_livros()
    inserir_livros()
    consultar_livros_disponiveis()
    atualizar_disponibilidade()
    ordenar_livros_por_ano()
    apagar_livros_antigos()
    criar_tabela_usuario()
    alterar_tabela_usuario()
    inserir_usuarios()
    mostrar_usuarios()
    apagar_tabela_usuario()

# Executa o programa
if __name__ == "__main__":
    main()