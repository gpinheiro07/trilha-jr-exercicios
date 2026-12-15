# ============================================================
# Variáveis de ambiente
# ============================================================

# export define a variável até você fechar o terminal
export ORCAR_ARQUIVO=/tmp/limites-teste.csv
echo $ORCAR_ARQUIVO

# O Python lê a variável com os.environ.get
python3 exemplos-aula/semana-04/01_terminal/ler_variavel.py

ORCAR_ARQUIVO=/tmp/outro.csv python exemplos-aula/semana-04/01_terminal/ler_variavel.py
python3 exemplos-aula/semana-04/01_terminal/ler_variavel.py
