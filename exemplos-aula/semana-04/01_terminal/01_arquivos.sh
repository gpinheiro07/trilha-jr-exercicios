# ============================================================
# Arquivos no terminal: cat, cp, mv, rm
# ============================================================


# Cria um arquivo de uma linha e mostra o conteúdo
echo "lazer,20000" > limites.csv
cat limites.csv                     # lazer,20000

# cp copia: o original continua onde estava
cp limites.csv limites.bak

# mv faz DUAS coisas diferentes:
#   - se o destino é uma pasta que existe, MOVE o arquivo para dentro dela
#   - se o destino não existe, RENOMEIA o arquivo
mv limites.bak backup

ls -l
# ... (os outros arquivos da pasta)
# -rw-r--r-- 1 ana ana 12 ... <- começa com "-": é um ARQUIVO
# -rw-r--r-- 1 ana ana 12 ...
# drwxr-xr-x 2 ana ana 4096 ... <- começa com "d": é uma PASTA

# rm apaga de vez
rm backup


# git clone baixa um repositório numa pasta nova, já com o remoto origin.
# git clone https://github.com/usuario/repositorio.git
