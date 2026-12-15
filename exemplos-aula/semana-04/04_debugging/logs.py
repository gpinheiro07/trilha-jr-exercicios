# ============================================================
# Logs: mensagens de diagnóstico com nível
# ============================================================
#   LOG_LEVEL=DEBUG python logs.py

# Níveis, do mais detalhado ao mais grave: DEBUG, INFO, WARNING, ERROR.
# O nível configurado é o mínimo que aparece.

import logging
import os


# Um logger por módulo. __name__ vira o nome que aparece no log.
logger = logging.getLogger(__name__)


def main() -> None:
    logging.basicConfig(level=os.environ.get("LOG_LEVEL", "WARNING"))
    logger.debug("Detalhe para quem está investigando")
    logger.info("Algo normal aconteceu")
    logger.warning("Algo estranho, mas o programa segue")
    logger.error("Algo deu errado")
    print("Saída do programa")


if __name__ == "__main__":
    main()
