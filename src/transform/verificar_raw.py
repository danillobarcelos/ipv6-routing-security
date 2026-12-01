import json
import os

from src.config import RAW_DIR

PASTA_ROAS = os.path.join(RAW_DIR, "manrs", "roas")

total_arquivos = 0
problemas = []

for rir in sorted(os.listdir(PASTA_ROAS)):
    pasta_rir = os.path.join(PASTA_ROAS, rir)

    for nome_arquivo in sorted(os.listdir(pasta_rir)):
        caminho = os.path.join(pasta_rir, nome_arquivo)
        with open(caminho, encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

        total_arquivos = total_arquivos + 1
        resumo = dados["summary"]
        paises = resumo.get("byEconomy")

        if paises is None:
            problemas.append(rir + " " + nome_arquivo + ": sem byEconomy")
            continue

        soma_paises = 0
        for pais in paises:
            soma_paises = soma_paises + pais["total"]

        if soma_paises != resumo["total"]:
            texto = rir + " " + nome_arquivo + ": soma dos países " + str(soma_paises)
            texto = texto + " diferente do total " + str(resumo["total"])
            problemas.append(texto)

        if resumo["total"] == 0:
            problemas.append(rir + " " + nome_arquivo + ": total zerado")

print("Arquivos verificados:", total_arquivos)
print("Problemas encontrados:", len(problemas))
for problema in problemas[:20]:
    print(problema)