import os

caminho = os.environ.get("ORCAR_ARQUIVO", "limites.csv")
print(f"Arquivo usado: {caminho}")
