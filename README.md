# Jogos PET

Coletânea de jogos em **Python + pygame** desenvolvidos por membros do
[PET CODE — UEL](https://github.com/PET-CODE-UEL).

São dois projetos independentes, cada um com seu próprio ambiente virtual,
suas dependências e seu README detalhado.

| Projeto | O que é | Autor |
|---|---|---|
| [**medieval-fighters**](medieval-fighters/) | Jogo de luta 2D local para dois jogadores: Necromante vs. Cavaleiro, em rounds com placar | [@JCsvg](https://github.com/JCsvg) |
| [**jogos-classicos**](jogos-classicos/) | Três clássicos reunidos por um menu: Ping-Pong, Xadrez e Torre de Hanói | [@Olavo266](https://github.com/Olavo266) |

## Começando

Cada projeto se instala e roda de forma independente. Escolha um e entre na pasta:

```bash
git clone https://github.com/PET-CODE-UEL/jogos-pet.git
cd jogos-pet/medieval-fighters      # ou: cd jogos-pet/jogos-classicos

python3 -m venv .env
.env/bin/pip install -r requirements.txt

./jogar.sh
```

O `jogar.sh` cuida de ativar o ambiente virtual e entrar no diretório correto —
os dois jogos carregam seus assets por caminho relativo e **não funcionam** se
executados de fora da pasta certa.

### No Linux, antes de tudo

O pygame depende de bibliotecas de áudio do sistema. Sem elas o
`pygame.mixer.init()` derruba o Medieval Fighters logo na inicialização:

```bash
sudo apt install libpulse0 libasound2t64
```

Se o pip não encontrar um wheel pronto para a sua versão do Python, ele compila o
pygame do zero — e aí também são necessários os headers do SDL2:

```bash
sudo apt install build-essential python3-dev \
    libsdl2-dev libsdl2-image-dev libsdl2-mixer-dev libsdl2-ttf-dev
```

## Requisitos

- Python 3 (testado no **3.14.4**)
- `pygame==2.6.1` — única dependência dos dois projetos

Os ambientes virtuais ficam em `<projeto>/.env/` e **não são versionados**: são
cerca de 44 MB cada e contêm caminhos absolutos da máquina onde foram criados.
Quem clonar o repositório recria o seu com os comandos acima.

## Estrutura

```
jogos-pet/
├── medieval-fighters/     # jogo de luta 2D
│   ├── jogar.sh
│   ├── README.md          # controles, regras e como as animações funcionam
│   └── src/
└── jogos-classicos/       # Ping-Pong, Xadrez e Torre de Hanói
    ├── jogar.sh
    ├── README.md          # controles e regras de cada um dos três
    ├── menu.py
    ├── pingpong.py
    ├── xadrez.py
    └── hanoi.py
```

Os READMEs de cada projeto trazem os controles completos, as regras e os detalhes
de implementação. Vale ler antes de jogar — o Medieval Fighters, em particular,
usa o **teclado numérico** para os ataques do Jogador 2.

## Créditos

- **Medieval Fighters** — [@JCsvg](https://github.com/JCsvg).
  Sprites do pacote *Fantasy Warrior*, em domínio público (CC-0).
- **Jogos Clássicos** — [@Olavo266](https://github.com/Olavo266).

Desenvolvido no âmbito do **PET CODE**, grupo do Programa de Educação Tutorial da
Universidade Estadual de Londrina que reúne Ciência da Computação e Design Gráfico.
