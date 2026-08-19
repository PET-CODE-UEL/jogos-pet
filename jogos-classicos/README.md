# Hub de Jogos

Coletânea de três jogos clássicos em Python com pygame, reunidos por um menu central:
**Ping-Pong**, **Xadrez** e **Torre de Hanói**.

![feito com](https://img.shields.io/badge/Python-3.14-blue) ![pygame](https://img.shields.io/badge/pygame-2.6.1-green)

## Como rodar

```bash
./jogar.sh                # abre o menu principal
./jogar.sh xadrez.py      # abre um jogo direto
```

O script já ativa o ambiente virtual e entra na pasta certa. Rodando na mão, **precisa
ser de dentro desta pasta** — o xadrez carrega as imagens das peças por caminho relativo:

```bash
.env/bin/python menu.py
```

Todos os jogos abrem em **tela cheia** (`FULLSCREEN | SCALED`), então a resolução se
adapta ao monitor sem distorcer. **`ESC` fecha** qualquer um deles.

## Instalação

O projeto usa um ambiente virtual próprio na pasta `.env/`:

```bash
python3 -m venv .env
.env/bin/pip install -r requirements.txt
```

Dependência única: `pygame==2.6.1`. Se o pip precisar compilar o pygame do zero
(quando não há wheel pronto para a sua versão do Python), instale também:

```bash
sudo apt install build-essential python3-dev \
    libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev
```

## Os jogos

### Menu — [`menu.py`](menu.py)

Tela inicial com os três botões. Ao clicar, abre o jogo escolhido em um processo
separado (`subprocess.run`) e volta para o menu quando ele fecha. `ESC` sai.

### Ping-Pong — [`pingpong.py`](pingpong.py)

Pong com quatro níveis de IA e três modos de jogo.

**No menu:**

| Tecla | Ação |
|---|---|
| `1` a `4` | Dificuldade: Fácil, Médio, Difícil, Impossível |
| `S` | 1 jogador (você contra a IA) |
| `M` | 2 jogadores no mesmo teclado |
| `E` | Modo espectador — IA contra IA |

**Jogando:**

| | Raquete esquerda | Raquete direita |
|---|---|---|
| 1 jogador | IA | `↑` / `↓` ou `W` / `S` |
| 2 jogadores | `W` / `S` | `↑` / `↓` |

`Backspace` volta ao menu a qualquer momento, `ESC` sai.

**Regras:** vence quem chegar a **5 pontos com 2 de vantagem** — empatado em 5, o jogo
continua até alguém abrir dois pontos. A bola **acelera 15% a cada duas rebatidas**,
então os pontos ficam progressivamente mais rápidos.

A dificuldade mexe na margem de erro e na velocidade da IA: no Fácil ela só reage quando
a bola passa de 75px do centro da raquete e se move a 4px por frame; no Impossível a
margem é 0 e a velocidade é 15px — ou seja, ela acompanha a bola perfeitamente.

### Xadrez — [`xadrez.py`](xadrez.py)

Tabuleiro completo, jogável no mouse: clique na peça para ver os destinos válidos
destacados, clique no destino para mover. Dá para jogar contra a IA ou dois jogadores
no mesmo computador (a escolha é feita no menu). `Backspace` volta ao menu, `ESC` sai.

**O que está implementado:** movimento correto de todas as peças, avanço duplo do peão
na primeira jogada, captura, e **promoção automática a rainha** ao chegar na última fileira.

**O que não está:** roque, *en passant*, e validação de xeque. A partida **termina quando
o rei é capturado**, não em xeque-mate — então é possível fazer um lance que deixa o
próprio rei em risco.

A IA joga com as pretas e é gulosa e simples: se existir alguma captura disponível, ela
faz a primeira que encontrar; se não houver nenhuma, escolhe um lance aleatório.

As peças são carregadas de [`pecas/`](pecas/). Se algum PNG faltar, o jogo não quebra —
desenha no lugar um círculo com a inicial da peça (P, T, C, B, D, R).

### Torre de Hanói — [`hanoi.py`](hanoi.py)

O quebra-cabeça clássico, de **2 a 9 discos** (escolhidos no menu inicial).

Clique em um pino para pegar o disco do topo e clique em outro para soltá-lo — a área de
clique é o terço da tela correspondente a cada pino. Um disco **não pode ser colocado
sobre outro menor**. O contador de movimentos fica no topo.

Você vence ao empilhar todos os discos no terceiro pino. O mínimo possível é
2ⁿ − 1 movimentos: 7 para 3 discos, 511 para 9. `Backspace` volta ao menu, `ESC` sai.

## Estrutura

```
jogos-classicos/
├── jogar.sh          # atalho para rodar (resolve venv + diretório)
├── requirements.txt
├── menu.py           # hub que abre os outros três
├── pingpong.py
├── xadrez.py
├── hanoi.py
└── pecas/            # PNGs das peças de xadrez (12 arquivos)
```

Cada jogo é um script independente e autocontido — todos rodam sozinhos, sem passar
pelo menu.

## Créditos

Desenvolvido por [@Olavo266](https://github.com/Olavo266) para o
[PET CODE — UEL](https://github.com/PET-CODE-UEL).

Parte da coletânea [jogos-pet](../README.md).
