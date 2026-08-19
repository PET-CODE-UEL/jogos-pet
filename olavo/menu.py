import pygame
import sys
import subprocess
import os

pygame.init()

# --- CONFIGURAÇÕES ---
LARGURA = 800
ALTURA = 600
# Configuração para Tela Cheia Responsiva
TELA = pygame.display.set_mode((LARGURA, ALTURA), pygame.FULLSCREEN | pygame.SCALED)
pygame.display.set_caption("Hub de Jogos")
CLOCK = pygame.time.Clock()

# Cores Modernas
BRANCO = (255, 255, 255)
PRETO_SOMBRA = (30, 30, 30)
COR_FUNDO1 = (20, 25, 40)
COR_FUNDO2 = (40, 50, 80)
COR_BOTAO = (0, 122, 255)
COR_BOTAO_HOVER = (88, 171, 255)

try:
    fonte_titulo = pygame.font.SysFont("segoeui", 50, bold=True)
    fonte_botao = pygame.font.SysFont("segoeui", 24, bold=True)
    fonte_ajuda = pygame.font.SysFont("segoeui", 14)
except:
    fonte_titulo = pygame.font.SysFont("arial", 50, bold=True)
    fonte_botao = pygame.font.SysFont("arial", 24, bold=True)
    fonte_ajuda = pygame.font.SysFont("arial", 14)

botoes = [
    {"texto": "Ping-Pong", "arquivo": "pingpong.py", "cor": COR_BOTAO, "hover": COR_BOTAO_HOVER},
    {"texto": "Xadrez", "arquivo": "xadrez.py", "cor": COR_BOTAO, "hover": COR_BOTAO_HOVER},
    {"texto": "Torre de Hanói", "arquivo": "hanoi.py", "cor": COR_BOTAO, "hover": COR_BOTAO_HOVER}
]

def criar_fundo():
    fundo = pygame.Surface((LARGURA, ALTURA))
    for y in range(ALTURA):
        fator = y / ALTURA
        r = int(COR_FUNDO1[0] * (1 - fator) + COR_FUNDO2[0] * fator)
        g = int(COR_FUNDO1[1] * (1 - fator) + COR_FUNDO2[1] * fator)
        b = int(COR_FUNDO1[2] * (1 - fator) + COR_FUNDO2[2] * fator)
        pygame.draw.line(fundo, (r, g, b), (0, y), (LARGURA, y))
    return fundo

FUNDO = criar_fundo()

def abrir_jogo(arquivo):
    if os.path.exists(arquivo):
        subprocess.run([sys.executable, arquivo])
    else:
        print(f"Erro: O arquivo '{arquivo}' não foi encontrado na pasta.")

# --- LOOP DO MENU ---
while True:
    TELA.blit(FUNDO, (0, 0))
    mx, my = pygame.mouse.get_pos()
    
    clicou = False
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            clicou = True

    txt_titulo = fonte_titulo.render("MENU PRINCIPAL", True, BRANCO)
    TELA.blit(txt_titulo, (LARGURA//2 - txt_titulo.get_width()//2, 80))

    larg_btn = 300
    alt_btn = 60
    espaco = 20
    inicio_y = 200

    for i, btn in enumerate(botoes):
        bx = LARGURA//2 - larg_btn//2
        by = inicio_y + i * (alt_btn + espaco)
        
        if bx <= mx <= bx + larg_btn and by <= my <= by + alt_btn:
            cor_atual = btn["hover"]
            if clicou:
                abrir_jogo(btn["arquivo"])
                clicou = False 
        else:
            cor_atual = btn["cor"]
            
        pygame.draw.rect(TELA, PRETO_SOMBRA, (bx + 3, by + 4, larg_btn, alt_btn), border_radius=15)
        pygame.draw.rect(TELA, cor_atual, (bx, by, larg_btn, alt_btn), border_radius=15)
        
        txt_btn = fonte_botao.render(btn["texto"], True, BRANCO)
        TELA.blit(txt_btn, (bx + larg_btn//2 - txt_btn.get_width()//2, by + alt_btn//2 - txt_btn.get_height()//2))

    pygame.display.flip()
    CLOCK.tick(60)