# ============================================================
# grep: procurar texto dentro de arquivos
# ============================================================

# Opções mais usadas:
#   -r  procura em todas as subpastas
#   -n  mostra o número de cada linha encontrada
#   -i  ignora a diferença entre maiúsculas e minúsculas

# Onde a função total_geral aparece?
grep -rn "total_geral"

# Listar todas as funções de uma pasta
grep -rn "def " exemplos-aula/semana-04/

# Com -i, "lazer", "Lazer" e "LAZER" contam igual
grep -i "LAZER" limites.csv

grep -rn "total geral"
