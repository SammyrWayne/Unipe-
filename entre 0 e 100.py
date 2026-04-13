 #Leia um valor e: verifique se eles está entre 0 e 100, caso o número esteja fora do intervalo, mostre na tela o valor.


num = int(input("Digite um número: "))

if 0 <= num <= 100:
    print("Dentro do intervalo")
else:
    print("Fora:", num)