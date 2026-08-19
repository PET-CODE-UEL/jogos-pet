#!/usr/bin/env bash
# Roda o Medieval Fighters usando o ambiente virtual .env desta pasta.
set -e
DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# main.py carrega os assets por caminho relativo, entao precisa rodar de dentro de src/
cd "$DIR/src"

# Sem libpulse/libasound o pygame.mixer.init() quebra; cai para o driver mudo.
if ! ldconfig -p | grep -qE 'libpulse\.so\.0|libasound\.so\.2'; then
    export SDL_AUDIODRIVER=dummy
    echo "[aviso] sem biblioteca de audio no sistema, rodando sem som"
    echo "        para ter som: sudo apt install libpulse0"
fi

exec "$DIR/.env/bin/python" main.py
