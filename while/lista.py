 
# Praticando LISTAS


print ("\n===== LISTA DE FRUTAS =====")
print ("Seja bem vindo!")

# Lista

frutas = ["maça", "banana", "laranja", "uva", "manga"]
nome = ["ANA", "jOÃO", "BIA", "LUIZA", "PEDRO"]
valores = [1,0, 3.5, 3.0, 12.9, 1.9]
nomes = []

# Variaveis de acrescentaç~co e remoção de elementos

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


fruta = input("Digite o nome da fruta novamente: ").strip().lower()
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


# OPÇÕES DE PAGAMENTO
   
print ("=== OPÇÕES DE PAGAMENTO ===")
print ("1-  pix")
print ("2-  cartão de credito")
print ("3-  cartão de débito")
   
pagamento = float (input("Digite a forma de pagamento: "))


if pagamento == 1:
    print ("Voce escolheu a forma de pagamento PIX")
    print 
print("O seu pedido da fruta está a caminho...")

if pagamento == 2:
    print ("Voce escolheu a forma de pagamento CARTÃO DE CRÉDITO")
    
    
cartão = input ("Digite o número do cartão: ")
print ("O número do cartão é:", cartão)

continuação_2 = input ("Deseja continuar? S/N")
print ("Pagamento realizado")
print ("O seu pedido da fruta está a caminho...")

if pagamento == 3:
    print ("Voce escolheu CARTÃO DE DÉBITO")
    
cartão_2 = input ("Digite o número do cartão: ")
print ("O número do cartão ´é:", cartão_2)

continuação_3 = input ("Deseja continuar? S/N")

if continuação_3 == pagamento == 3:
    print ("Pagamento realizado")
    print ("O seu pedidp da fruta está a caminho...")
