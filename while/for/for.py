# Iterando sobre uma lista
#Neste exemplo, o laço for 
# percorre cada elemento da 
# lista “frutas” e atribui o
# valor de cada elemento à variável “fruta”. 
# Em seguida, imprimimos a variável “fruta” na tela.

frutas = ["maça", "banana", "laranja"]

for frutas in frutas:
  print(frutas)

# Utilizamos a função range () para gerar uma sequencia de números. 
# Neste exemplo 1 a 5 e imprime cada número da tela.

for i in range (1,6):
    print (i)
else:
    ("Laço concluido")
    
# Com a utilização do break

frutas = ["maça", "banana", "laranja"]
for fruta in frutas:
    if fruta == 'banana':
        break
    print (fruta)
    
for i in range (1, 10, 2):
    print (i) 
    
    
numero = 17

for i in range (2, numero):
    if numero % i == 0: 
        break
    
print ("O numero", numero, "é primo.")