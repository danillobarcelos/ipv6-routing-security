import os

import duckdb

from src.config import RAIZ, RAW_DIR, PROCESSED_DIR

PASTA_SQL = os.path.join(RAIZ, "sql")
PASTA_BANCO = os.path.join(RAIZ, "data", "warehouse")
CAMINHO_BANCO = os.path.join(PASTA_BANCO, "ipv6.duckdb")

ETAPAS = [
    "01_silver_manrs_roas.sql",
    "04_dim_pais_rir.sql",
    "05_gold_manrs_roas_entidade.sql",
]
CONFERENCIAS = [
    "02_conferencias.sql",
    "03_paises_em_mais_de_um_rir.sql",
]


def ler_sql(nome_arquivo):
    caminho = os.path.join(PASTA_SQL, nome_arquivo)
    with open(caminho, encoding="utf-8") as arquivo:
        texto = arquivo.read()
    texto = texto.replace("{RAW_DIR}", RAW_DIR.replace("\\", "/"))
    texto = texto.replace("{PROCESSED_DIR}", PROCESSED_DIR.replace("\\", "/"))
    return texto


def carregar():
    os.makedirs(PASTA_BANCO, exist_ok=True)
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    conexao = duckdb.connect(CAMINHO_BANCO)

    for nome_arquivo in ETAPAS:
        conexao.execute(ler_sql(nome_arquivo))
        print("ok:", nome_arquivo)

    for nome_arquivo in CONFERENCIAS:
        resultado = conexao.execute(ler_sql(nome_arquivo)).fetchall()
        print(nome_arquivo, "->", len(resultado), "linhas")
        for linha in resultado[:10]:
            print("   ", linha)

    conexao.close()


if __name__ == "__main__":
    carregar()