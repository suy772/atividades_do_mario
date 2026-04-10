total = 0
while (True):
    num = float(input("digite um número (0 para parar.): "))
    if num == 0:
       break
    total += num
print(f"a soma dos números é {total}.")