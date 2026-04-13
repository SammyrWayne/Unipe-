#Leia dois números e: Verifique se são iguais ou diferentes. Sendo diferentes mostre a diferença entre eles.


a = int(input("Número 1: "))
b = int(input("Número 2: "))

if a == b:
    print("Iguais")
else:
    print("Diferença:", abs(a - b))