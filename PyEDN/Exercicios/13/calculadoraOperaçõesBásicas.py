def calculadora():
    n1 = float(input("Número 1: "))
    n2 = float(input("Número 2: "))
    op = input("Operação (+, -, *, /): ")

    if op == '+':
        print("Resultado:", n1 + n2)
    elif op == '-':
        print("Resultado:", n1 - n2)
    elif op == '*':
        print("Resultado:", n1 * n2)
    elif op == '/':
        if n2 != 0:
            print("Resultado:", n1 / n2)
        else:
            print("Não pode dividir por zero!")
    else:
        print("Operação inválida.")

calculadora()