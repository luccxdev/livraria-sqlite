# 📘 Projeto: Sistema de Gerenciamento de Livraria com SQLite

Este projeto implementa operações básicas de **banco de dados em Python** usando a biblioteca **sqlite3**.  
O código realiza o gerenciamento de **livros** e **usuários**, permitindo inserir, consultar, atualizar, ordenar e apagar registros diretamente em um banco de dados SQLite local (`livraria.db`).

---

## 🧩 Parte 1: Explicação do Código

### 🧠 Descrição resumida do que foi implementado

O programa executa de forma sequencial as seguintes etapas:

1. **Conecta ao banco de dados** `livraria.db` (criado automaticamente caso não exista).  
2. **Cria a tabela `Livros`**, com informações como título, autor, ano, gênero e disponibilidade.  
3. **Insere 5 livros** na tabela.  
4. **Consulta livros disponíveis** (onde `disponivel = 1`).  
5. **Atualiza a disponibilidade** de um livro específico.  
6. **Ordena livros por ano** (do mais novo ao mais antigo).  
7. **Apaga livros antigos**, publicados antes de 2020.  
8. **Cria a tabela `Usuario`** e adiciona uma nova coluna `idade`.  
9. **Insere 5 usuários** fictícios e exibe os registros.  
10. **Apaga a tabela `Usuario`** ao final da execução.

Todas as operações são realizadas com comandos SQL usando a biblioteca `sqlite3`.

---

### ▶️ Como executar o projeto

#### 1. Clone o repositório
```bash
git clone https://github.com/seu-usuario/livraria-sqlite.git
cd livraria-sqlite
```

#### 2. Crie e ative o ambiente virtual

**Linux/macOS**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

#### 3. Execute o programa principal
```bash
python livraria.py
```

O programa criará automaticamente o banco de dados `livraria.db` e executará todas as etapas do processo.

---

### 🗂️ Estrutura das tabelas criadas

#### **Tabela Livros**

| Coluna     | Tipo    | Restrições                          |
|-------------|----------|------------------------------------|
| id          | INTEGER | PRIMARY KEY AUTOINCREMENT          |
| titulo      | TEXT    | NOT NULL, UNIQUE                   |
| autor       | TEXT    |                                    |
| ano         | INTEGER |                                    |
| genero      | TEXT    |                                    |
| disponivel  | INTEGER | 0 ou 1 (representa disponibilidade) |

#### **Tabela Usuario**

| Coluna | Tipo    | Restrições                 |
|--------|----------|----------------------------|
| id     | INTEGER | PRIMARY KEY AUTOINCREMENT  |
| nome   | TEXT    |                            |
| idade  | INTEGER |                            |

---

## 📚 Parte 2: Questões Teóricas

### 🔹 Fundamentos de Bancos de Dados

**1. Por que os bancos de dados são essenciais em aplicações modernas?**  
Bancos de dados permitem armazenar e gerenciar grandes volumes de informações de forma organizada, facilitando o acesso rápido e seguro aos dados, o que é fundamental em sistemas corporativos, sites e aplicativos.  
🔗 [Fonte](https://www.etice.ce.gov.br/2023/07/25/10-razoes-que-explicam-a-importancia-dos-bancos-de-dados-nos-dias-de-hoje/)

**2. Quais são as duas principais categorias de bancos de dados existentes?**  
- **Relacionais (SQL):** armazenam dados em tabelas estruturadas e usam linguagem SQL.  
- **Não Relacionais (NoSQL):** voltados para dados não estruturados, como documentos, grafos ou pares chave-valor.  
🔗 [Fonte](https://www.opservices.com.br/files/bancos-de-dados.pdf)

**3. Em quais cenários é recomendado utilizar um banco de dados relacional?**  
Ideal em sistemas que exigem integridade, consistência e relações bem definidas entre tabelas, como e-commerce, bancos e sistemas ERP.  
🔗 [Fonte](https://www.nutanix.com/pt_br/info/database)

**4. De que forma os recursos de hardware afetam a performance de um banco de dados?**  
CPU, memória e disco influenciam diretamente na velocidade de processamento e acesso aos dados. Quanto melhor o hardware, maior o desempenho.  
🔗 [Fonte](https://www.linkedin.com/advice/0/what-role-does-hardware-play-database-performance-nsyyf)

**5. O que significa escalabilidade no contexto de bancos de dados?**  
Capacidade de lidar com aumento de carga de trabalho sem perda de desempenho.  
- **Vertical:** adicionar recursos ao mesmo servidor.  
- **Horizontal:** adicionar mais servidores ao sistema.  
🔗 [Fonte](https://aerospike.com/blog/vertical-vs-horizontal-scaling/)

**6. Qual a relevância de organizar corretamente os dados em bancos relacionais?**  
A normalização evita redundância, melhora a integridade dos dados e otimiza o armazenamento.  
🔗 [Fonte](https://blog.invgate.com/pt/normalizacao-de-dados)

**7. Como escolher entre SQL e NoSQL para um novo projeto?**  
Depende da estrutura dos dados e das necessidades de escalabilidade:  
- **SQL:** ideal para dados estruturados e relações complexas.  
- **NoSQL:** melhor para alto volume e flexibilidade.  
🔗 [Fonte](https://appwrite.io/blog/post/sql-vs-nosql)

---

### 🔹 Comandos SQL

| Questão | Resumo | Fonte |
|----------|--------|--------|
| **SELECT** | Recupera dados de uma tabela. | [Betrybe](https://blog.betrybe.com/sql/) |
| **DML x DDL** | DML manipula dados (INSERT, UPDATE, DELETE). DDL define estrutura (CREATE, ALTER, DROP). | [Betrybe](https://blog.betrybe.com/sql/) |
| **WHERE** | Filtra registros com base em condições. | [Betrybe](https://blog.betrybe.com/sql/) |
| **PRIMARY KEY** | Garante unicidade e integridade dos registros. | [DevMedia](https://www.devmedia.com.br/sql-aprenda-a-utilizar-a-chave-primaria-e-a-chave-estrangeira/37636) |
| **UPDATE** | Atualiza registros existentes em uma tabela. | [Betrybe](https://blog.betrybe.com/sql-update/) |
| **DELETE vs DROP** | DELETE remove registros; DROP remove toda a tabela. | [Betrybe](https://blog.betrybe.com/sql/sql-delete/) |
| **ORDER BY** | Ordena resultados de consultas (ASC/DESC). | [DevMedia](https://www.devmedia.com.br/sql-order-by/41225) |
| **LIMIT** | Define o número máximo de linhas retornadas. | [DevMedia](https://www.devmedia.com.br/sql-limit/41216) |

---

### 🔹 Outros Conceitos

**1. Integração com o back-end:**  
Permite comunicação entre o servidor e os dados da aplicação, garantindo persistência e segurança.  
🔗 [Fonte](https://www.stackx.com.br/post/banco-de-dados-e-back-end)

**2. Views:**  
Consultas salvas que funcionam como tabelas virtuais, simplificando acessos complexos.  
🔗 [Fonte](https://www.devmedia.com.br/introducao-a-views/1614)

**3. Propriedades ACID:**  
Garantem segurança e confiabilidade nas transações — Atomicidade, Consistência, Isolamento e Durabilidade.  
🔗 [Fonte](https://www.databricks.com/br/glossary/acid-transactions)

**4. Princípio do Privilégio Mínimo:**  
Usuários devem ter acesso apenas ao necessário para suas funções, reduzindo riscos de segurança.  
🔗 [Fonte](https://www.paloaltonetworks.com.br/cyberpedia/what-is-the-principle-of-least-privilege)
