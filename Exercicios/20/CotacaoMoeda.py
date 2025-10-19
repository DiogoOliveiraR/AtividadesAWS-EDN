import requests

moeda = input("Digite a sigla da moeda (ex: USD, EUR): ")
url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"

resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    chave = moeda.upper() + 'BRL'

    if chave in dados:
        info = dados[chave]
        print("Moeda:", info['name'])
        print("Valor atual:", info['bid'])
        print("Máxima do dia:", info['high'])
        print("Mínima do dia:", info['low'])
        print("Última atualização:", info['create_date'])
    else:
        print("Moeda não encontrada.")
else:
    print("Erro ao acessar a API.")
