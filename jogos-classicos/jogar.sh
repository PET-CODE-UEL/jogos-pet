#!/usr/bin/env bash
# Roda o hub de jogos (ou um jogo especifico) usando o .env desta pasta.
#   ./jogar.sh            -> abre o menu
#   ./jogar.sh xadrez.py  -> abre direto o xadrez
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# os jogos carregam as pecas por caminho relativo (pecas/*.png)
cd "$DIR"

if ! ldconfig -p | grep -qE 'libpulse\.so\.0|libasound\.so\.2'; then
    export SDL_AUDIODRIVER=dummy
fi

exec "$DIR/.env/bin/python" "${1:-menu.py}"
