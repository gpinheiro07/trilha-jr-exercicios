import logging
import os


logger = logging.getLogger(__name__)


def formatar_reais(valor_centavos: int) -> str:
    reais, centavos = divmod(valor_centavos, 100)
    return f"R$ {reais},{centavos:02d}"


def ler_inteiro(pergunta: str) -> int:
    while True:
        texto = input(pergunta).strip()
        if texto.isdigit():
            return int(texto)
        print(f"Valor inválido: {texto}. Digite só números.")


def main() -> None:
    valor_centavos = ler_inteiro("Valor em centavos: ")
    pessoas = ler_inteiro("Número de pessoas: ")
    logger.debug(f"Valor {valor_centavos}, pessoas {pessoas}")
    while pessoas == 0:
        print("O número de pessoas precisa ser positivo.")
        pessoas = ler_inteiro("Número de pessoas: ")
    print(f"{formatar_reais(valor_centavos // pessoas)} por pessoa")


if __name__ == "__main__":
    logging.basicConfig(level=os.environ.get("LOG_LEVEL", "WARNING"))    
    main()


#LOG_LEVEL=DEBUG python3 opcionais/semana-04/exercicios-04.py
