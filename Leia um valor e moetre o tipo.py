 #Leia um valor e: Mostre o tipo; Se for numérico (após conversão) → mostre o quadrado.

valor = input("Digite algo: ")

print("Tipo:", type(valor))

try:
    num = float(valor)
    print("Quadrado:", num ** 2)
except:
    print("Não numérico")