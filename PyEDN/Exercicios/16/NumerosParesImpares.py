def pares_impares():
    pares = 0
    impares = 0
    n = int(input("Quantos números? "))

    for _ in range(n):
        num = int(input("Número: "))
        if num % 2 == 0:
            pares += 1
        else:
            impares += 1

    print("Pares:", pares)
    print("Ímpares:", impares)

pares_impares()