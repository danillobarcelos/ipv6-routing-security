import sys

import duckdb
import os

from src.config import RAIZ

CAMINHO_BANCO = os.path.join(RAIZ, "data", "warehouse", "ipv6.duckdb")

if len(sys.argv) < 2:
    print("Uso: python -m src.transform.consultar caminho\\do\\arquivo.sql")
    raise SystemExit(1)

caminho_sql = sys.argv[1]
with open(caminho_sql, encoding="utf-8") as arquivo:
    texto = arquivo.read()

conexao = duckdb.connect(CAMINHO_BANCO, read_only=True)
conexao.sql(texto).show(max_rows=200)
conexao.close()