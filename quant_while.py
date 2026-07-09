print("---- CALCULADORA DE QUANTIDADE DE BAIANOS ---- ")


# Começo da TELA
print ("Seja bem vindo!")


NOME = input ("DIGITE SEU NOME:")
Cont = input ("Deseja continuar? S/N")


#Saber quantos baianos participaram da pesquisa


quant_total_pesquisa = 1


while quant_total_pesquisa < 100:
      I = int(input("Digite sua idade:"))
      E = input("Digite seu estado")
quant_baianos = 0
if E == "BA" or E == "Bahia" or E == "bahia" or E == "ba":
    quant_baianos += 1
    print ("Voce é baiana ou baiano!")
   
usuario1 = 1
if usuario1 == 1:
    print(f"quantidade de baianos: {quant_baianos}")
else:
    print ("quantidade de baianos: 0")


 # quant_ media  
