compras = []

while True:
    produto = input ("Produto (fim encerra):")
    if produto.lower()== "fim":
        break
    compras.append(produto)
for item in compras:
    print (item)
    