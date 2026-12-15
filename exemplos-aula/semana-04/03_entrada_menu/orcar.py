# ============================================================
# Menu em laço, com os limites guardados em memória
# ============================================================
from dataclasses import dataclass


@dataclass
class Orcamento:
    categoria: str
    limite_centavos: int

    def __post_init__(self) -> None:
        if self.categoria.strip() == "":
            raise ValueError("A categoria não pode ser vazia.")
        if not isinstance(self.limite_centavos, int) or self.limite_centavos <= 0:
            raise ValueError(f"Limite inválido: {self.limite_centavos}. Use um inteiro positivo, em centavos.")


def confirmar(pergunta: str) -> bool:
    while True:
        resposta = input(f"{pergunta} (s/n): ").strip().lower()
        if resposta in ("s", "n"):
            return resposta == "s"
        print(f"Resposta inválida: {resposta}. Digite s ou n.")


def definir_limite(orcamentos: list[Orcamento]) -> None:
    try:
        categoria = input("Categoria (Enter para geral): ").strip()
        if categoria == "":
            categoria = "geral"
        texto = input("Limite em centavos: ").strip()
        if not texto.isdigit():
            raise ValueError(f"Limite inválido: {texto}. Digite só números.")
        orcamento = Orcamento(categoria, int(texto))
    except ValueError as erro:
        print(f"Erro: {erro}")
        return
    if confirmar(f"Salvar {orcamento.limite_centavos} centavos para {orcamento.categoria}?"):
        orcamentos.append(orcamento)
        print("Limite salvo.")


def listar_limites(orcamentos: list[Orcamento]) -> None:
    if not orcamentos:
        print("Nenhum limite definido.")
    for orcamento in orcamentos:
        # :<20 alinha à esquerda em 20 colunas; :>10 alinha à direita em 10
        print(f"{orcamento.categoria:<20}{orcamento.limite_centavos:>10} centavos")


def main() -> None:
    orcamentos: list[Orcamento] = []
    while True:
        print()
        print("1 - Definir limite")
        print("2 - Listar limites")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            definir_limite(orcamentos)
        elif opcao == "2":
            listar_limites(orcamentos)
        elif opcao == "0":
            break 
        else:
            print(f"Opção inválida: {opcao}")


if __name__ == "__main__":
    main()
