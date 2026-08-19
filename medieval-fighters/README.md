# Medieval Fighters

Jogo de luta 2D local para dois jogadores, feito em Python com pygame. Um **Necromante**
enfrenta um **Cavaleiro** em partidas de rounds, com placar acumulado.

![feito com](https://img.shields.io/badge/Python-3.14-blue) ![pygame](https://img.shields.io/badge/pygame-2.6.1-green)

## Como rodar

```bash
./jogar.sh
```

O script já ativa o ambiente virtual e entra na pasta certa. Se preferir rodar na mão,
**precisa ser de dentro de `src/`** — os assets são carregados por caminho relativo:

```bash
cd src
../.env/bin/python main.py
```

## Instalação

O projeto usa um ambiente virtual próprio na pasta `.env/`:

```bash
python3 -m venv .env
.env/bin/pip install -r requirements.txt
```

Dependência única: `pygame==2.6.1`.

No Linux, o pygame precisa das bibliotecas de áudio do sistema — sem elas o
`pygame.mixer.init()` derruba o jogo logo na inicialização:

```bash
sudo apt install libpulse0 libasound2t64
```

Se o pip não achar um wheel pronto para a sua versão do Python, ele compila o pygame
do zero, e aí também são necessários os headers do SDL2:

```bash
sudo apt install build-essential python3-dev \
    libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev
```

## Controles

O jogo é **local, dois jogadores no mesmo teclado**.

| | Jogador 1 — Necromante (esquerda) | Jogador 2 — Cavaleiro (direita) |
|---|---|---|
| Mover | `A` / `D` | `←` / `→` |
| Pular | `W` | `↑` |
| Ataque 1 | `R` | `1` do teclado numérico |
| Ataque 2 | `T` | `2` do teclado numérico |

> **Atenção:** os ataques do Jogador 2 são as teclas `1` e `2` **do teclado numérico**
> (`K_KP1` / `K_KP2`), não as da linha de cima. Em notebook sem numpad, é preciso
> ativar o Num Lock com `Fn` ou remapear as teclas em [`lutador.py`](src/lutador.py).

Para sair, feche a janela — o jogo não tem tecla de saída.

## Regras

- Cada lutador começa com **200 de vida**; cada golpe acertado tira **40**, ou seja,
  **5 acertos derrubam** o adversário.
- O round começa depois de uma **contagem regressiva de 3 segundos**.
- Quem derruba o outro marca **1 ponto**. Passados **2 segundos**, os lutadores voltam
  com vida cheia e um novo round começa. O placar continua acumulando.
- Enquanto está atacando ou levando dano, o lutador não aceita novos comandos, e cada
  golpe tem um tempo de recarga (40 frames após atacar, 30 após apanhar).

## Estrutura

```
medieval-fighters/
├── jogar.sh              # atalho para rodar (resolve venv + diretório)
├── requirements.txt
├── Instruções            # resumo dos controles
├── docs/
└── src/
    ├── main.py           # janela, loop principal, placar e rounds
    ├── lutador.py        # classe Lutador: animação, física, ataque e dano
    ├── configuracoes.py  # constantes: tamanhos, cores, física, escalas
    ├── configuracoes.spec# receita do PyInstaller usada para gerar o .exe
    ├── GAME.exe          # build antigo para Windows (não é usado no Linux)
    └── suporte/
        ├── audios/       # music.mp3, sword.wav, magic.wav
        ├── fontes/       # turok.ttf
        └── imagens/      # background, ícone de vitória e spritesheets
```

### Como as animações funcionam

Cada personagem é uma spritesheet única em grade. O `Lutador` fatia a folha em
`carregando_Imgaens()` usando dois dados de [`configuracoes.py`](src/configuracoes.py):
o **tamanho da célula** (162px para o Cavaleiro, 250px para o Necromante) e a **lista de
frames por animação**, definida em [`main.py`](src/main.py).

Cada linha da folha é uma ação, nesta ordem:

| Linha | Ação | Cavaleiro | Necromante |
|---|---|---|---|
| 0 | Parado | 10 frames | 8 |
| 1 | Correndo | 8 | 8 |
| 2 | Pulando | 1 | 1 |
| 3 | Ataque 1 | 7 | 8 |
| 4 | Ataque 2 | 7 | 8 |
| 5 | Levando dano | 3 | 3 |
| 6 | Morte | 7 | 7 |

O `offset` em `configuracoes.py` corrige a diferença entre a caixa de colisão
(80x180) e o desenho do sprite, que é bem maior que ela.

## Créditos

Desenvolvido por [@JCsvg](https://github.com/JCsvg) para o
[PET CODE — UEL](https://github.com/PET-CODE-UEL).

Sprites do pacote *Fantasy Warrior*, distribuído em **Creative Commons Zero (CC-0)** —
veja [`License.txt`](src/suporte/imagens/warrior/License.txt).

Parte da coletânea [jogos-pet](../README.md).
