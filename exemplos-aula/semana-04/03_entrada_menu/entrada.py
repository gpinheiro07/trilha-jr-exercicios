# ============================================================
# input(): a resposta é sempre texto (str)
# ============================================================

texto = input("Limite em centavos: ")
print(type(texto))
print(repr(texto))

texto = texto.strip()
if texto.isdigit():
    limite_centavos = int(texto)
    print(f"Metade do limite: {limite_centavos // 2} centavos")
else:
    print(f"Limite inválido: {texto}. Digite só números.")


print(" 3550".isdigit())
print("-5".isdigit())
print("35,50".isdigit())
print("3550".isdigit())

categoria = input("Categoria (Enter para geral): ").strip()
if categoria == "":
    categoria = "geral"
print(f"Categoria: {categoria}")
