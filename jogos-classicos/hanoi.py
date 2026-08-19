import pygame
import sys

pygame.init()

# --- CONFIGURAÇÕES GLOBAIS ---
LARGURA_JANELA = 800
ALTURA_JANELA = 600
# Configuração para Tela Cheia Responsiva
TELA = pygame.display.set_mode((LARGURA_JANELA, ALTURA_JANELA), pygame.FULLSCREEN | pygame.SCALED)
pygame.display.set_caption("Torre de Hanói - Premium")
CLOCK = pygame.time.Clock()

BRANCO = (255, 255, 255)
PRETO_SOMBRA = (30, 30, 30)
CINZA_BASE = (80, 75, 75)
CINZA_HASTE = (160, 155, 155)
VERDE_VITORIA = (76, 217, 100)
AZUL_BOTAO = (0, 122, 255)
AZUL_BOTAO_HOVER = (88, 171, 255)

CORES_DISCOS = {
    1: (255, 90, 90), 2: (255, 153, 51), 3: (255, 214, 10),
    4: (52, 199, 89), 5: (0, 199, 190), 6: (48, 176, 199),
    7: (0, 122, 255), 8: (88, 86, 214), 9: (175, 82, 222)
}

try:
    fonte_titulo = pygame.font.SysFont("segoeui", 40, bold=True)
    fonte_padrao = pygame.font.SysFont("segoeui", 22, bold=True)
    fonte_pequena = pygame.font.SysFont("segoeui", 14)
except:
    fonte_titulo = pygame.font.SysFont("arial", 40, bold=True)
    fonte_padrao = pygame.font.SysFont("arial", 22, bold=True)
    fonte_pequena = pygame.font.SysFont("arial", 14)

tela_atual = "MENU"
num_discos = 3
movimentos = 0
pinos = [[], [], []]
pino_selecionado = -1

def criar_fundo_gradiente():
    fundo = pygame.Surface((LARGURA_JANELA, ALTURA_JANELA))
    for y in range(ALTURA_JANELA):
        fator = y / ALTURA_JANELA
        r = int(20 + fator * 20)
        g = int(25 + fator * 25)
        b = int(40 + fator * 10)
        pygame.draw.line(fundo, (r, g, b), (0, y), (LARGURA_JANELA, y))
    return fundo

FUNDO_RENDERIZADO = criar_fundo_gradiente()

def desenhar_disco(x, y, larg, alt, cor, selecionado=False):
    sombra_y = y - 10 if selecionado else y
    pygame.draw.rect(TELA, PRETO_SOMBRA, (x + 3, sombra_y + 4, larg, alt), border_radius=10)
    y_final = y - 15 if selecionado else y
    pygame.draw.rect(TELA, cor, (x, y_final, larg, alt), border_radius=10)
    brilho = (min(cor[0] + 60, 255), min(cor[1] + 60, 255), min(cor[2] + 60, 255))
    pygame.draw.rect(TELA, brilho, (x + larg * 0.1, y_final + 3, larg * 0.8, alt * 0.2), border_radius=5)
    if selecionado:
        pygame.draw.rect(TELA, BRANCO, (x - 2, y_final - 2, larg + 4, alt + 4), 3, border_radius=12)

def iniciar_jogo(n):
    global num_discos, movimentos, pino_selecionado, tela_atual
    num_discos = n
    movimentos = 0
    pino_selecionado = -1
    pinos[0] = list(range(n, 0, -1))
    pinos[1] = []
    pinos[2] = []
    tela_atual = "JOGO"

def tentar_mover(origem, destino):
    global movimentos, tela_atual
    if origem == destino or not pinos[origem]: return
    disco = pinos[origem][-1]
    if not pinos[destino] or pinos[destino][-1] > disco:
        pinos[destino].append(pinos[origem].pop())
        movimentos += 1
        if len(pinos[2]) == num_discos:
            tela_atual = "VITORIA"

while True:
    TELA.blit(FUNDO_RENDERIZADO, (0, 0))
    mx, my = pygame.mouse.get_pos()
    
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            elif evento.key == pygame.K_BACKSPACE:
                tela_atual = "MENU"
                pino_selecionado = -1
            elif tela_atual == "VITORIA" and evento.key == pygame.K_SPACE:
                tela_atual = "MENU"
                
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            if tela_atual == "MENU":
                for i in range(2, 10):
                    bx = 120 + ((i - 2) % 4) * 140
                    linha = (i - 2) // 4
                    by = 280 + linha * 100
                    if bx <= mx <= bx + 120 and by <= my <= by + 50:
                        iniciar_jogo(i)
            elif tela_atual == "JOGO":
                pino_clicado = -1
                terco_tela = LARGURA_JANELA // 3
                if mx < terco_tela: pino_clicado = 0
                elif mx < terco_tela * 2: pino_clicado = 1
                else: pino_clicado = 2
                    
                if pino_selecionado == -1:
                    if pinos[pino_clicado]: pino_selecionado = pino_clicado
                else:
                    tentar_mover(pino_selecionado, pino_clicado)
                    pino_selecionado = -1

    if tela_atual == "MENU":
        txt_titulo = fonte_titulo.render("TORRE DE HANÓI", True, BRANCO)
        txt_sub = fonte_padrao.render("Selecione o número de discos", True, (200, 200, 200))
        TELA.blit(txt_titulo, (LARGURA_JANELA//2 - txt_titulo.get_width()//2, 120))
        TELA.blit(txt_sub, (LARGURA_JANELA//2 - txt_sub.get_width()//2, 180))
        
        for i in range(2, 10):
            bx = 120 + ((i - 2) % 4) * 140
            linha = (i - 2) // 4
            by = 280 + linha * 100
            cor_botao = AZUL_BOTAO_HOVER if (bx <= mx <= bx + 120 and by <= my <= by + 50) else AZUL_BOTAO
            pygame.draw.rect(TELA, PRETO_SOMBRA, (bx + 2, by + 4, 120, 50), border_radius=12)
            pygame.draw.rect(TELA, cor_botao, (bx, by, 120, 50), border_radius=12)
            txt_num = fonte_padrao.render(f"{i} Discos", True, BRANCO)
            TELA.blit(txt_num, (bx + 60 - txt_num.get_width()//2, by + 25 - txt_num.get_height()//2))
            
    elif tela_atual in ("JOGO", "VITORIA"):
        txt_mov = fonte_padrao.render(f"Movimentos: {movimentos}", True, BRANCO)
        txt_ajuda = fonte_pequena.render("BACKSPACE: Menu  |  ESC: Sair", True, (180, 180, 180))
        TELA.blit(txt_mov, (30, 20))
        TELA.blit(txt_ajuda, (LARGURA_JANELA - txt_ajuda.get_width() - 30, 25))
        
        if tela_atual == "VITORIA":
            txt_vit = fonte_titulo.render("NÍVEL CONCLUÍDO!", True, VERDE_VITORIA)
            txt_voltar = fonte_padrao.render("Pressione ESPAÇO para voltar ao menu", True, BRANCO)
            s_vitoria = pygame.Surface((LARGURA_JANELA, 140))
            s_vitoria.set_alpha(180)
            s_vitoria.fill((0, 0, 0))
            TELA.blit(s_vitoria, (0, 80))
            TELA.blit(txt_vit, (LARGURA_JANELA//2 - txt_vit.get_width()//2, 100))
            TELA.blit(txt_voltar, (LARGURA_JANELA//2 - txt_voltar.get_width()//2, 160))
            
        centro_x = [150, 400, 650]
        base_y = 520
        for p in range(3):
            pygame.draw.rect(TELA, PRETO_SOMBRA, (centro_x[p] - 2, base_y - 296, 14, 300), border_radius=5)
            pygame.draw.rect(TELA, PRETO_SOMBRA, (centro_x[p] - 118, base_y + 4, 236, 24), border_radius=8)
            pygame.draw.rect(TELA, CINZA_HASTE, (centro_x[p] - 5, base_y - 300, 10, 300), border_radius=5)
            pygame.draw.rect(TELA, CINZA_BASE, (centro_x[p] - 120, base_y, 240, 24), border_radius=8)
            
            if pino_selecionado == p:
                pygame.draw.polygon(TELA, BRANCO, [(centro_x[p], base_y - 340), (centro_x[p] - 10, base_y - 355), (centro_x[p] + 10, base_y - 355)])
                
            for i, tam in enumerate(pinos[p]):
                larg = 50 + (tam * 20)
                alt = 28
                px = centro_x[p] - (larg // 2)
                py = base_y - (i + 1) * alt
                eh_selecionado = (pino_selecionado == p and i == len(pinos[p]) - 1)
                desenhar_disco(px, py, larg, alt, CORES_DISCOS[tam], selecionado=eh_selecionado)

    pygame.display.flip()
    CLOCK.tick(60)