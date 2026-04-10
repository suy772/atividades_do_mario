qtd = int(input("Quantidade de livros: "))
liv = 0,35 * 32,99
if qtd == 1:
    total = liv + 4
    print(f"o valor será de {total} reais.")
elif qtd > 1:
    total2 = (liv + qtd) + 4 + ((qtd - 1) * 0.80)
    print(f"o valor será de {total2} reais.")
elif qtd == 0:
    print("Não há nenhum produto.")