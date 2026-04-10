num = int(input("digite um número inteiro positivo: "))
soma_divisores = 0
divisor = 1
while divisor < num:
    if num % divisor == 0:
        soma_divisores += divisor
    divisor += 1
if soma_divisores == num:
    print(f"{num} Tá perfeito amigo!!")
else:
    print(f"{num} Tá horroroso amigo.")
        