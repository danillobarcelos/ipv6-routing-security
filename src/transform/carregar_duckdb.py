import os

import duckdb

from src.config import RAIZ, RAW_DIR

PASTA_SQL = os.path.join(RAIZ, "sql")
PASTA_BANCO = os.path.join(RAIZ, "data", "warehouse")
CAMINHO_BANCO = os.path.join(PASTA_BANCO, "ipv6.duckdb")


def ler_sql(nome_arquivo):
    caminho = os.path.join(PASTA_SQL, nome_arquivo)
    with open(caminho, encoding="utf-8") as arquivo:
        texto = arquivo.read()
    pasta_raw = RAW_DIR.replace("\\", "/")
    return texto.replace("{RAW_DIR}", pasta_raw)


def carregar():
    os.makedirs(PASTA_BANCO, exist_ok=True)
    conexao = duckdb.connect(CAMINHO_BANCO)

    conexao.execute(ler_sql("01_silver_manrs_roas.sql"))

    linhas_pais = conexao.execute("SELECT COUNT(*) FROM silver_manrs_roas_pais").fetchone()[0]
    linhas_rir = conexao.execute("SELECT COUNT(*) FROM silver_manrs_roas_rir").fetchone()[0]
    print("Linhas em silver_manrs_roas_pais:", linhas_pais)
    print("Linhas em silver_manrs_roas_rir:", linhas_rir)

    for nome_arquivo in ["02_conferencias.sql", "03_paises_em_mais_de_um_rir.sql"]:
        resultado = conexao.execute(ler_sql(nome_arquivo)).fetchall()
        print(nome_arquivo, "->", len(resultado), "linhas")
        for linha in resultado[:10]:
            print("   ", linha)

    conexao.close()


if __name__ == "__main__":
    carregar()