while(True):
  num1 = float(input("insira o primeiro número: "))
  num2 = float(input("insira o segundo número: "))
  opc = input("insira a operação (+, -, *, /): ")

  if opc == "+":
    print(num1 + num2)
  elif opc == "-":
    print(num1 - num2)
  elif opc == "*":
    print(num1 * num2)
  elif opc == "/":
    print(num1 / num2)