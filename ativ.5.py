hr = int(input("Hora atual (0-23)"))
epr = int(input("Quantidade de horas até o alarme: "))
alm = (hr + epr) % 24
print(f"seu alarme tocará as {alm} horas.")