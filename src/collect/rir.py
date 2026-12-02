import os

import requests

from src.config import RAW_DIR

RIRS = ["afrinic", "apnic", "arin", "lacnic", "ripencc"]
BASE_URL = "https://ftp.lacnic.net/pub/stats"


def descobrir_data_do_arquivo(texto):
    for linha in texto.splitlines():
        if linha.startswith("#") or linha.strip() == "":
            continue
        partes = linha.split("|")
        return partes[5]
    return None


def coletar():
    falhas = []

    for rir in RIRS:
        url = BASE_URL + "/" + rir + "/delegated-" + rir + "-extended-latest"
        try:
            resposta = requests.get(url, timeout=300)
            resposta.raise_for_status()
        except requests.RequestException as erro:
            print("FALHA:", rir, erro)
            falhas.append(rir)
            continue

        data_arquivo = descobrir_data_do_arquivo(resposta.text)
        pasta = os.path.join(RAW_DIR, "rir", rir)
        os.makedirs(pasta, exist_ok=True)
        nome = "delegated-" + rir + "-extended-" + data_arquivo + ".txt"
        caminho = os.path.join(pasta, nome)

        if os.path.exists(caminho):
            print("já existe:", nome)
            continue

        with open(caminho, "wb") as arquivo:
            arquivo.write(resposta.content)
        print("ok:", nome, len(resposta.text.splitlines()), "linhas")

    if len(falhas) > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    coletar()