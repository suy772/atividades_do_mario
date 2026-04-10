import random
res = random.randint (1, 11)
while True:
    num = int(input("advinhe o número (1-10): "))
    if num == res: 
        print("acertou!!")
        break
    else:
        print("errouuuu! tente de novo.")
