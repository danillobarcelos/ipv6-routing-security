import requests

url = "https://observatory.manrs.org/api/v2/stats/roas"
parametros = {"economy": "BR"}

resposta = requests.get(url, params=parametros, timeout=30)
print(resposta.status_code)

dados = resposta.json()
resumo = dados["summary"]
print("Total:", resumo["total"])

for versao in resumo["byVersion"]:
    print("IPv", versao["ipVersion"], "- válidos:", versao["valid"], "de", versao["total"])