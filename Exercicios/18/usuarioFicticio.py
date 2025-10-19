import requests

resposta = requests.get("https://randomuser.me/api/")

if resposta.status_code == 200:
    dados = resposta.json()
    usuario = dados['results'][0]

    nome = usuario['name']['first'] + ' ' + usuario['name']['last']
    email = usuario['email']
    pais = usuario['location']['country']

    print("Nome:", nome)
    print("Email:", email)
    print("País:", pais)
else:
    print("Erro ao acessar a API.")