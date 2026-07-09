print ("\n===== LISTA DE FRUTAS =====")
print ("Seja bem vindo!")


frutas = ["maça", "banana", "laranja", "uva", "manga"]
nome = ["ANA", "jOÃO", "BIA", "LUIZA", "PEDRO"]
valores = [1,0, 3.5, 3.0, 12.9, 1.9]
nomes = []


nomes.insert(0, "ANA")
nomes.insert(1, "JOÃO")
nomes.insert(2, "BIA")
nomes.insert(3, "LUIZA")
nomes.insert(4, "PEDRO")
valores.append(1.0)
frutas.append("maça")
frutas.remove("maça")


NOME = input ("Digite seu nome em letra maíuscula:")


if NOME == "ANA" or NOME == "jOÃO" or NOME == "BIA" or NOME == "LUIZA" or NOME == "PEDRO":
    print("seu nome está na lista")
else:
    print("Seu nome não está na lista.")
   
frutas = input ("Digite a fruta que voce deseja:")


if frutas == "maça" and frutas == "MAÇA" or frutas == "banana" or frutas == "laranja" or frutas == "uva" or frutas == "maça":
    print (" A fruta que voce deseja está na lista")
   
valores = {"maça": 1.0, "banana": 2.0, "laranja": 3.5}


fruta = input("Digite a fruta: ").strip().lower()
valor = valores.get(fruta)


if valor is not None:
    print(f"O valor da {fruta} é {valor:.2f}")
else:
    print("Fruta não encontrada")
   
endereço = input (" Digite seu endereço: ")
print("Seu enderço é:", endereço)


continuação = input ("Deseja continuar? S/N")


if continuação == "S" or continuação == "s":
    print ("Voce deseja continuar.")
else:
    print ("Voce não deseja continuar.")
   
   
print ("=== OPÇÕES DE PAGAMENTO ===")
print ("1- PiX")
print ("2- Cartão de credito")
print ("3 - Cartão de débito")
   
pagamento = float (input("Digite a forma de pagamento: "))


if pagamento == 1:
    print ("Voce escolheu a forma de pagamento PIX")
    print
print("O seu pedido da fruta está a caminho...")




