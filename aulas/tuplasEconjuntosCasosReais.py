lista = []

for a in range(5):
    item = input("Digite um valor: ")
    lista.append(item)
if "Descomplica" in lista:
    print([f"{item}" for item in lista if item == "Descomplica"])

print("Lista completa:", lista)