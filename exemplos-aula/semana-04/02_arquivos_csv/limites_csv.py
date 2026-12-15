# ============================================================
# CSV: gravar registros e ler de volta
# ============================================================
import csv

with open("limites.csv", "w", newline="", encoding="utf-8") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["lazer", 20000])
    escritor.writerow(["casa, contas fixas", 150000])   # vírgula dentro do texto
    escritor.writerow(["transporte", 8000])


with open("limites.csv", newline="", encoding="utf-8") as arquivo:
    for linha in csv.reader(arquivo):
        print(linha)

maior_categoria = ""
maior_limite = 0
with open("limites.csv", newline="", encoding="utf-8") as arquivo:
    for categoria, limite in csv.reader(arquivo): 
        if int(limite) > maior_limite:
            maior_categoria, maior_limite = categoria, int(limite)
print(f"Maior limite: {maior_categoria} ({maior_limite} centavos)")
