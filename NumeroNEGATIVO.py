#Leia um numero, se for par e positivo, ou par e negativo, caso o contrario, IMPAR

num = int(input("Digite o numero: "))

if num >= 0 and num % 2:
    print("Positivo! ", num)
else:
    print("Negativo! ")