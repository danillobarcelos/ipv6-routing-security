import json
import os
import time

import requests

from src.config import MANRS_BASE_URL, RAW_DIR

RIRS = ["apnic", "ripencc", "arin", "afrinic", "lacnic"]
PASTA_ROAS = os.path.join(RAW_DIR, "manrs", "roas")
ULTIMOS_MESES = None


def buscar_json(caminho, parametros):
    url = MANRS_BASE_URL + caminho
    resposta = requests.get(url, params=parametros, timeout=30)
    resposta.raise_for_status()
    return resposta.json()


def salvar_json(dados, caminho_arquivo):
    pasta = os.path.dirname(caminho_arquivo)
    os.makedirs(pasta, exist_ok=True)
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False)


def listar_meses():
    dados = buscar_json("/filters", {"type": "rir"})
    datas = dados["datesAvailable"]
    meses = datas["dataRange"]
    incompletos = datas.get("incompleteMonths")
    if incompletos is None:
        incompletos = []

    meses_prontos = []
    for mes in meses:
        if mes not in incompletos:
            meses_prontos.append(mes)

    meses_prontos.sort()
    return meses_prontos


def coletar():
    meses = listar_meses()
    if ULTIMOS_MESES is not None:
        meses = meses[-ULTIMOS_MESES:]

    ultimo_mes = meses[-1]
    falhas = []

    for mes in meses:
        for rir in RIRS:
            arquivo = os.path.join(PASTA_ROAS, rir, mes + ".json")

            if os.path.exists(arquivo) and mes != ultimo_mes:
                continue

            parametros = {"region": rir, "month": mes + "-01T00:00:00Z"}
            try:
                dados = buscar_json("/stats/roas", parametros)
                salvar_json(dados, arquivo)
                print("ok:", rir, mes)
            except requests.RequestException as erro:
                print("FALHA:", rir, mes, erro)
                falhas.append(rir + " " + mes)

            time.sleep(0.5)

    if len(falhas) > 0:
        print("Total de falhas:", len(falhas))
        raise SystemExit(1)


if __name__ == "__main__":
    coletar()