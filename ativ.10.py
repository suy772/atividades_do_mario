import random
res = random.randint(1, 101)
while True:
    num1 = int(input("tente advinhar o número entre 1 e 100!!: "))
    if num1 == res:
        print("seu palpite está correto!!")
        break
    elif num1 < res:
        print("chuta mais alto, amigo.")
    else:
        print("mais baixo doido")
print(f"arrasou divo! Vocẽ acertou o número {res}")