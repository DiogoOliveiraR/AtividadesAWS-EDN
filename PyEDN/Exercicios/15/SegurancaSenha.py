def verifica_senha():
    senha = input("Senha: ")

    if len(senha) < 8:
        print("Senha curta!")
    elif not any(c.isdigit() for c in senha):
        print("Precisa ter número!")
    else:
        print("Senha ok!")

verifica_senha()