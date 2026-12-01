# =====================================================================
# 1. EXEMPLO SIMPLES (Básico da Aula)
# =====================================================================
tupla = (1, 2, 3, 4, 5)

if 6 in tupla:
    print("O número 6 está na tupla.")
else:
    print("O número 6 não está na tupla.")


# =====================================================================
# 2. EXEMPLO PRÁTICO: TUPLAS NO BANCO DE PRODUTOS E VENDAS
# =====================================================================
# Na prática, usamos tuplas com o banco de Produtos e Vendas para:
# A) Receber cada linha do SELECT: (id_produto, nome, categoria, preco)
# B) Definir regras fixas que não podem mudar no meio do sistema (ex: categorias com desconto ou formas de pagamento aceitas)

import sqlite3

print("\n--- Exemplo Prático: Tuplas no Banco de Produtos e Vendas ---")

# 1. Criamos o banco fictício com as tabelas PRODUTOS e VENDAS
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE produtos (
        id_produto INT,
        nome VARCHAR(50),
        categoria VARCHAR(30),
        preco DECIMAL(10, 2)
    )
""")

# 2. Cada produto que vai para o banco é uma TUPLA: (id, nome, categoria, preco)
produtos_cadastrados = [
    (1, "Notebook Gamer", "Eletrônicos", 4500.00),
    (2, "Mouse Sem Fio", "Acessórios", 120.00),
    (3, "Cadeira Ergonômica", "Móveis", 950.00),
    (4, "Monitor 27 Pol", "Eletrônicos", 1300.00),
]
cursor.executemany("INSERT INTO produtos VALUES (?, ?, ?, ?)", produtos_cadastrados)
conexao.commit()

# 3. Tupla fixa com as categorias que entram na promoção do dia (imutável por segurança)
CATEGORIAS_EM_PROMOCAO = ("Eletrônicos", "Acessórios")

# 4. Consultando os produtos no banco
cursor.execute("SELECT id_produto, nome, categoria, preco FROM produtos")
for linha_tupla in cursor.fetchall():
    # O banco devolve uma tupla: ex (1, 'Notebook Gamer', 'Eletrônicos', 4500.0)
    id_prod, nome, categoria, preco = linha_tupla

    # Mesmo "if ... in tupla:" da aula!
    if categoria in CATEGORIAS_EM_PROMOCAO:
        print(f"[PROMOÇÃO] {nome} ({categoria}) - R$ {preco:.2f} | Tupla do banco: {linha_tupla}")
    else:
        print(f"[PREÇO NORMAL] {nome} ({categoria}) - R$ {preco:.2f}")

conexao.close()

