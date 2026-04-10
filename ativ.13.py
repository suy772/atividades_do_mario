idade = int(input("sua idade é: "))
if idade >=18 and idade <65:
    print("voce é adulto")
elif idade >= 65:
    print("voce é idoso")
elif idade >12 and idade <18:
    print("voce é adolescente")
else:
    print("voce é criança")