temp = float(input("Digite a temperatura: "))
unidade_origem = input("Unidade de origem (C, F, K): ").upper()
unidade_destino = input("Unidade para converter (C, F, K): ").upper()

def para_celsius(t, origem):
    if origem == "C":
        return t
    elif origem == "F":
        return (t - 32) * 5/9
    elif origem == "K":
        return t - 273.15
    else:
        return None

def de_celsius(t, destino):
    if destino == "C":
        return t
    elif destino == "F":
        return t * 9/5 + 32
    elif destino == "K":
        return t + 273.15
    else:
        return None

celsius = para_celsius(temp, unidade_origem)

if celsius is None:
    print("Unidade de origem inválida!")
else:
    resultado = de_celsius(celsius, unidade_destino)
    if resultado is None:
        print("Unidade de destino inválida!")
    else:
        print(f"{temp}°{unidade_origem} equivalem a {resultado:.2f}°{unidade_destino}")
