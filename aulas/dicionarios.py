# =====================================================================
# 1. EXEMPLO SIMPLES (Básico da Aula)
# =====================================================================
lista = {"nome": "João", "idade": 30, "cidade": "São Paulo"}

print(lista["nome"])  # Acessando o valor associado à chave "nome"


# =====================================================================
# 2. EXEMPLO PRÁTICO: DICIONÁRIOS NO BANCO DE PRODUTOS E VENDAS
# =====================================================================
# Por que Dicionários são tão usados com Banco de Dados (Produtos e Vendas)?
# 1) Na Tupla você acessa pela posição: linha[0], linha[2] (difícil lembrar qual coluna é qual!)
# 2) No Dicionário você acessa pelo NOME DA COLUNA: produto["nome"], venda["quantidade"]!
# 3) Quando uma venda chega de um site ou app (em formato JSON), ela chega exatamente como um Dicionário!

import sqlite3

print("\n--- Exemplo Prático: Dicionários no Banco de Produtos e Vendas ---")

conexao = sqlite3.connect(":memory:")
# Esta linha faz o banco devolver cada linha com acesso por NOME DE COLUNA (como um Dicionário!)
conexao.row_factory = sqlite3.Row
cursor = conexao.cursor()

# Criando as duas tabelas do nosso banco fictício: PRODUTOS e VENDAS
cursor.execute("""
    CREATE TABLE produtos (
        id_produto INT PRIMARY KEY,
        nome VARCHAR(50),
        preco DECIMAL(10, 2)
    )
""")
cursor.execute("""
    CREATE TABLE vendas (
        id_venda INT PRIMARY KEY,
        id_produto INT,
        quantidade INT,
        forma_pagamento VARCHAR(20)
    )
""")

# Inserindo produtos usando uma lista de DICIONÁRIOS (repare no :id_produto, :nome, :preco igual ao Oracle!)
catalogo_produtos = [
    {"id_produto": 1, "nome": "Arroz 5kg", "preco": 25.90},
    {"id_produto": 2, "nome": "Café 500g", "preco": 18.50},
    {"id_produto": 3, "nome": "Azeite 500ml", "preco": 42.00},
]
cursor.executemany(
    "INSERT INTO produtos VALUES (:id_produto, :nome, :preco)",
    catalogo_produtos,
)

# Inserindo vendas também com DICIONÁRIOS
vendas_do_dia = [
    {"id_venda": 101, "id_produto": 1, "quantidade": 2, "forma_pagamento": "PIX"},
    {"id_venda": 102, "id_produto": 2, "quantidade": 3, "forma_pagamento": "Cartão"},
    {"id_venda": 103, "id_produto": 3, "quantidade": 1, "forma_pagamento": "PIX"},
]
cursor.executemany(
    "INSERT INTO vendas VALUES (:id_venda, :id_produto, :quantidade, :forma_pagamento)",
    vendas_do_dia,
)
conexao.commit()

# Consultando VENDAS + PRODUTOS (JOIN) e lendo cada coluna pelo NOME (chave do dicionário)!
cursor.execute("""
    SELECT
        v.id_venda,
        p.nome AS nome_produto,
        p.preco,
        v.quantidade,
        (p.preco * v.quantidade) AS valor_total,
        v.forma_pagamento
    FROM vendas v
    INNER JOIN produtos p ON p.id_produto = v.id_produto
""")

for linha in cursor.fetchall():
    # Convertendo a linha do banco em um dicionário Python:
    venda = dict(linha)

    # Agora acessamos venda["nome_produto"] e venda["valor_total"], igualzinho ao lista["nome"] da aula!
    print(
        f"Venda #{venda['id_venda']}: {venda['quantidade']}x {venda['nome_produto']} "
        f"= R$ {venda['valor_total']:.2f} ({venda['forma_pagamento']})"
    )

conexao.close()
