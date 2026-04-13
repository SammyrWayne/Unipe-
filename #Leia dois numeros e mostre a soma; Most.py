#Leia dois numeros e mostre a soma; Mostre qual è maior e quais sao iguais

num1 = int(input("Número 1: "))
num2 = int(input("Número 2: "))

print("Soma:", num1 + num2)

if num1 > num2:
    print("Maior:", num1)
elif num2 > num1:
    print("Maior:", num2)
else:
    print("Iguais")