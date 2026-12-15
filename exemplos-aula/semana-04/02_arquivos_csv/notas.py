# ============================================================
# Ler e gravar arquivos: os modos "w" e "a"
# ============================================================

# open(caminho, modo):
#   "r"  lê (é o padrão quando o modo não é informado)
#   "w"  APAGA o conteúdo ao abrir e escreve do zero
#   "a"  acrescenta no fim, sem apagar

with open("notas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Revisar limite de lazer\n")

with open("notas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("Cancelar streaming\n")

with open("notas.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Conferir fatura do cartão\n")
