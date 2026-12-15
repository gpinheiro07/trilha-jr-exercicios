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


limites = [("lazer", 20000), ("mercado", 0)]
for categoria, valor in limites:
    orcamento = Orcamento(categoria, valor)
    print(f"{orcamento.categoria}: {orcamento.limite_centavos}")
