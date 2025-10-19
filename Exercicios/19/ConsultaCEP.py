import requests

cep = input("Digite o CEP (somente números): ")
url = f"https://viacep.com.br/ws/{cep}/json/"

resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()

    if 'erro' in dados:
        print("CEP não encontrado.")
    else:
        print("Logradouro:", dados['logradouro'])
        print("Bairro:", dados['bairro'])
        print("Cidade:", dados['localidade'])
        print("Estado:", dados['uf'])
else:
    print("Erro ao acessar a API.")
