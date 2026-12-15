# ============================================================
# Permissões e scripts executáveis
# ============================================================

cat exemplos-aula/semana-04/01_terminal/mostra.sh

ls -l exemplos-aula/semana-04/01_terminal/mostra.sh
./exemplos-aula/semana-04/01_terminal/mostra.sh

# Como ler -rw-r--r-- (são 4 partes):
#
#   -      rw-      r--      r--
#   tipo   dono     grupo    outros
#
#   tipo:  "-" arquivo, "d" pasta
#   r = ler (read), w = escrever (write), x = executar (execute)
#   "-" no lugar de uma letra = essa permissão falta

#Dar permissão de execução
chmod +x /exemplos-aula/semana-04/01_terminal/mostra.sh
ls -l /exemplos-aula/semana-04/01_terminal/mostra.sh
./exemplos-aula/semana-04/01_terminal/mostra.sh

#Tirar permissão de execução
chmod -x /exemplos-aula/semana-04/01_terminal/mostra.sh
