

# TERMINAR ESSE PROGRAMA!!!!!!

print("---- CALCULADORA DE QUANTIDADE DE BAIANOS ---- ")


# Começo da TELA

print ("Seja bem vindo a caculadora de quantidade de baianos!")


NOME = input ("DIGITE SEU NOME:")
Cont = input ("Deseja continuar? S/N")


# Saber quantos baianos participaram da pesquisa

quant_total_pesquisa = 0
soma_idades = 0
quant_baianos = 0

while quant_total_pesquisa < 100:
    idade = int(input("Digite sua idade: "))
    estado = input("Digite seu estado: ")

    soma_idades += idade
    quant_total_pesquisa += 1

    if estado == "ba" or estado == "bahia" or estado == "BAHIA" or estado == "BA":
        quant_baianos += 1
        print("Voce é baiana ou baiano!")

    continuar = input("Deseja continuar? S/N: ")
    if continuar != "S":
        break

print(f"quantidade de baianos: {quant_baianos}")

# quant_media

if quant_total_pesquisa > 0:
    quant_media = soma_idades / quant_total_pesquisa
    print(f"quant_media: {quant_media}")
else:
    print("quant_media: 0")