# =====================================================================
# 1. EXEMPLO SIMPLES (Básico da Aula)
# =====================================================================
tupla = (1, 2, 3, 4, 5)

if 6 in tupla:
    print("O número 6 está na tupla.")
else:
    print("O número 6 não está na tupla.")


# =====================================================================
# 2. EXEMPLO AVANÇADO: TUPLAS COM BANCO DE DADOS (Estilo Schema HR Oracle)
# =====================================================================
# Na prática, usamos tuplas com Banco de Dados em 3 situações:
# A) O banco devolve cada linha de um SELECT como uma TUPLA: (id, nome, cargo, salario)
# B) Usamos tuplas para definir listas fixas (imutáveis), igual ao operador IN (...) do SQL
# C) Passamos filtros para o SQL usando uma tupla de parâmetros

import sqlite3

print("\n--- Exemplo Prático: Consulta ao Banco de Dados ---")

# 1. Criamos um banco em memória simulando a tabela EMPLOYEES do Oracle (Schema HR)
conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()
cursor.execute("""
    CREATE TABLE employees (
        employee_id INT,
        first_name VARCHAR(50),
        job_id VARCHAR(20),
        salary NUMBER(10, 2)
    )
""")

# 2. Inserindo registros: repare que cada linha do banco é uma TUPLA!
funcionarios = [
    (100, "Steven", "AD_PRES", 24000.00),
    (103, "Alexander", "IT_PROG", 9000.00),
    (104, "Bruce", "IT_PROG", 6000.00),
    (108, "Nancy", "FI_MGR", 12008.00),
]
cursor.executemany("INSERT INTO employees VALUES (?, ?, ?, ?)", funcionarios)
conexao.commit()

# 3. Tupla de cargos com acesso ao servidor de produção (imutável por segurança, ninguém altera por engano)
# É a mesma lógica do SQL: WHERE job_id IN ('IT_PROG', 'AD_PRES', 'DBA')
CARGOS_COM_ACESSO_PRODUCAO = ("IT_PROG", "AD_PRES", "DBA")

# 4. Fazendo um SELECT no banco:
cursor.execute("SELECT employee_id, first_name, job_id, salary FROM employees")
linhas_do_banco = cursor.fetchall()

for linha in linhas_do_banco:
    # Cada 'linha' que vem do banco É UMA TUPLA! Ex: (103, 'Alexander', 'IT_PROG', 9000.0)
    # Podemos "desempacotar" a tupla em variáveis separadas:
    id_func, nome, cargo, salario = linha

    # E aqui usamos exatamente o mesmo "if ... in tupla:" da sua aula!
    if cargo in CARGOS_COM_ACESSO_PRODUCAO:
        print(f"[LIBERADO] {nome} (Cargo: {cargo}) está na tupla de acesso ao banco! Linha bruta: {linha}")
    else:
        print(f"[BLOQUEADO] {nome} (Cargo: {cargo}) NÃO está na tupla de acesso.")

conexao.close()

