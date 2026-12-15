# ============================================================
# Ler um arquivo que talvez ainda não exista
# ============================================================

try:
    with open("lembretes.txt", encoding="utf-8") as arquivo:
        for linha in arquivo:
            print(linha.strip())
except FileNotFoundError:
    print("Ainda não há lembretes")
