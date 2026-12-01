# =====================================================================
# 1. EXEMPLO SIMPLES (Básico da Aula)
# =====================================================================
a = {1,3,5,7,9}
b = {2,4,3,6,8,10}

print (set(a.intersection(b)))


# =====================================================================
# 2. EXEMPLO PRÁTICO (Curto e Direto): BANCO DE PRODUTOS E VENDAS
# =====================================================================
import sqlite3

con = sqlite3.connect(":memory:")
con.execute("CREATE TABLE produtos (nome TEXT)")
con.execute("CREATE TABLE vendas (nome_produto TEXT)")

# Cadastramos 4 produtos no estoque, mas só 2 tiveram vendas (com repetição no dia)
con.executemany("INSERT INTO produtos VALUES (?)", [("Arroz",), ("Feijão",), ("Café",), ("Azeite",)])
con.executemany("INSERT INTO vendas VALUES (?)", [("Arroz",), ("Café",), ("Arroz",), ("Café",)])

# O set() elimina duplicatas na hora! (Mesmo "Arroz" vendendo 2x, vira 1 item único no conjunto)
estoque = {linha[0] for linha in con.execute("SELECT nome FROM produtos")}
vendidos = {linha[0] for linha in con.execute("SELECT nome_produto FROM vendas")}

print("\n--- Análise Rápida de Engenharia de Dados com Conjuntos ---")
print("1. Produtos vendidos hoje (sem repetição):", estoque.intersection(vendidos))
print("2. Produtos ENCALHADOS (no estoque, mas 0 vendas):", estoque.difference(vendidos))
print("3. Erro de sistema (vendido sem estar no cadastro):", vendidos.difference(estoque))
con.close()


