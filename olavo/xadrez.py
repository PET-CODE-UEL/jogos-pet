import pygame
import sys
import random

pygame.init()

# --- CONFIGURAÇÕES GLOBAIS ---
LARGURA_JANELA = 600
ALTURA_JANELA = 600
# Configuração para Tela Cheia Responsiva
TELA = pygame.display.set_mode((LARGURA_JANELA, ALTURA_JANELA), pygame.FULLSCREEN | pygame.SCALED)
pygame.display.set_caption("Xadrez - Python")
CLOCK = pygame.time.Clock()

PRETO_RGB = (25, 25, 25)
BRANCO_RGB = (255, 255, 255)
VERDE_CLARO = (127, 230, 127)
MARROM_CLARO = (230, 204, 153)
MARROM_ESCURO = (153, 102, 51)
AZUL_BOTAO = (51, 51, 204)
VERDE_BOTAO = (51, 153, 51)

fonte_titulo = pygame.font.SysFont("timesnewroman", 32)
fonte_botoes = pygame.font.SysFont("helvetica", 18)
fonte_pecas = pygame.font.SysFont("timesnewroman", 40, bold=True)
fonte_ajuda = pygame.font.SysFont("helvetica", 12)

VAZIO = 0
PEAO, TORRE, CAVALO, BISPO, RAINHA, REI = 1, 2, 3, 4, 5, 6
BRANCO, PRETO = 1, -1

tela_atual = "MENU"
modo_vs_ia = False
turno = BRANCO
vencedor = 0

tabuleiro = [[VAZIO for _ in range(8)] for _ in range(8)]
sel_x, sel_y = -1, -1
movimentos_possiveis = []
EVENTO_IA = pygame.USEREVENT + 1
IMAGENS = {}

def resetar_tabuleiro():
    global tabuleiro, turno, sel_x, sel_y, movimentos_possiveis
    tabuleiro = [[VAZIO for _ in range(8)] for _ in range(8)]
    ordem = [TORRE, CAVALO, BISPO, RAINHA, REI, BISPO, CAVALO, TORRE]
    for x in range(8):
        tabuleiro[7][x] = ordem[x] * PRETO
        tabuleiro[6][x] = PEAO * PRETO
        tabuleiro[1][x] = PEAO * BRANCO
        tabuleiro[0][x] = ordem[x] * BRANCO
    turno = BRANCO
    sel_x, sel_y = -1, -1
    movimentos_possiveis.clear()

def dentro_do_tabuleiro(x, y): return 0 <= x < 8 and 0 <= y < 8

def eh_alvo_valido(x, y, cor_peca):
    if not dentro_do_tabuleiro(x, y): return False
    peca_alvo = tabuleiro[y][x]
    if peca_alvo == VAZIO: return True
    return (cor_peca == BRANCO and peca_alvo < 0) or (cor_peca == PRETO and peca_alvo > 0)

def gerar_movimentos(px, py):
    moves = []
    peca = abs(tabuleiro[py][px])
    cor = BRANCO if tabuleiro[py][px] > 0 else PRETO
    dir_y = cor

    if peca == PEAO:
        if dentro_do_tabuleiro(px, py + dir_y) and tabuleiro[py + dir_y][px] == VAZIO:
            moves.append((px, py + dir_y))
            if (cor == BRANCO and py == 1) or (cor == PRETO and py == 6):
                if tabuleiro[py + (dir_y * 2)][px] == VAZIO: moves.append((px, py + (dir_y * 2)))
        if eh_alvo_valido(px - 1, py + dir_y, cor) and tabuleiro[py + dir_y][px - 1] != VAZIO: moves.append((px - 1, py + dir_y))
        if eh_alvo_valido(px + 1, py + dir_y, cor) and tabuleiro[py + dir_y][px + 1] != VAZIO: moves.append((px + 1, py + dir_y))
    elif peca == CAVALO:
        dx, dy = [1, 2, 2, 1, -1, -2, -2, -1], [2, 1, -1, -2, -2, -1, 1, 2]
        for i in range(8):
            if eh_alvo_valido(px + dx[i], py + dy[i], cor): moves.append((px + dx[i], py + dy[i]))
    elif peca == REI:
        for y in range(-1, 2):
            for x in range(-1, 2):
                if x == 0 and y == 0: continue
                if eh_alvo_valido(px + x, py + y, cor): moves.append((px + x, py + y))
    else:
        direcoes = []
        if peca in (TORRE, RAINHA): direcoes.extend([(1, 0), (-1, 0), (0, 1), (0, -1)])
        if peca in (BISPO, RAINHA): direcoes.extend([(1, 1), (1, -1), (-1, 1), (-1, -1)])
        for dx, dy in direcoes:
            for i in range(1, 8):
                tx, ty = px + (dx * i), py + (dy * i)
                if not dentro_do_tabuleiro(tx, ty): break
                alvo = tabuleiro[ty][tx]
                if alvo == VAZIO: moves.append((tx, ty))
                else:
                    if (cor == BRANCO and alvo < 0) or (cor == PRETO and alvo > 0): moves.append((tx, ty))
                    break
    return moves

def realizar_movimento(ox, oy, dx, dy):
    global vencedor, tela_atual, turno, sel_x, sel_y, movimentos_possiveis
    if abs(tabuleiro[dy][dx]) == REI:
        vencedor = turno
        tela_atual = "GAME_OVER"
    tabuleiro[dy][dx] = tabuleiro[oy][ox]
    tabuleiro[oy][ox] = VAZIO
    if abs(tabuleiro[dy][dx]) == PEAO and (dy == 0 or dy == 7):
        tabuleiro[dy][dx] = RAINHA if turno == BRANCO else -RAINHA
    turno *= -1
    sel_x, sel_y = -1, -1
    movimentos_possiveis.clear()

def vez_da_ia():
    todos_movimentos = []
    for y in range(8):
        for x in range(8):
            if tabuleiro[y][x] < 0:
                moves = gerar_movimentos(x, y)
                for mx, my in moves: todos_movimentos.append((x, y, mx, my))
    if not todos_movimentos: return
    for ox, oy, dx, dy in todos_movimentos:
        if tabuleiro[dy][dx] > 0:
            realizar_movimento(ox, oy, dx, dy)
            return
    escolhido = random.choice(todos_movimentos)
    realizar_movimento(escolhido[0], escolhido[1], escolhido[2], escolhido[3])

def simbolo_peca(p):
    t = abs(p)
    return 'P' if t==PEAO else 'T' if t==TORRE else 'C' if t==CAVALO else 'B' if t==BISPO else 'D' if t==RAINHA else 'R' if t==REI else ' '

def carregar_imagens():
    tam_casa = LARGURA_JANELA // 8
    nomes_ficheiros = {
        PEAO * BRANCO: 'pecas/peao_b.png', TORRE * BRANCO: 'pecas/torre_b.png', CAVALO * BRANCO: 'pecas/cavalo_b.png', BISPO * BRANCO: 'pecas/bispo_b.png', RAINHA * BRANCO: 'pecas/rainha_b.png', REI * BRANCO: 'pecas/rei_b.png',
        PEAO * PRETO: 'pecas/peao_p.png', TORRE * PRETO: 'pecas/torre_p.png', CAVALO * PRETO: 'pecas/cavalo_p.png', BISPO * PRETO: 'pecas/bispo_p.png', RAINHA * PRETO: 'pecas/rainha_p.png', REI * PRETO: 'pecas/rei_p.png'
    }
    for peca, ficheiro in nomes_ficheiros.items():
        try:
            img = pygame.image.load(ficheiro).convert_alpha()
            img.set_colorkey((255, 255, 255))
            IMAGENS[peca] = pygame.transform.smoothscale(img, (tam_casa, tam_casa))
        except FileNotFoundError:
            surf = pygame.Surface((tam_casa, tam_casa), pygame.SRCALPHA)
            cor_f = BRANCO_RGB if peca > 0 else PRETO_RGB
            pygame.draw.circle(surf, cor_f, (tam_casa//2, tam_casa//2), tam_casa//3)
            txt = fonte_pecas.render(simbolo_peca(peca), True, PRETO_RGB if peca > 0 else BRANCO_RGB)
            surf.blit(txt, (tam_casa//2 - txt.get_width()//2, tam_casa//2 - txt.get_height()//2))
            IMAGENS[peca] = surf

carregar_imagens()

while True:
    TELA.fill(PRETO_RGB)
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
            elif tela_atual == "GAME_OVER" and evento.key == pygame.K_SPACE:
                tela_atual = "MENU"
        elif evento.type == EVENTO_IA and tela_atual == "JOGO" and turno == PRETO and modo_vs_ia:
            vez_da_ia()
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            mx, my = evento.pos
            if tela_atual == "MENU":
                if 200 <= mx <= 400 and 250 <= my <= 300:
                    modo_vs_ia = True
                    resetar_tabuleiro()
                    tela_atual = "JOGO"
                elif 200 <= mx <= 400 and 350 <= my <= 400:
                    modo_vs_ia = False
                    resetar_tabuleiro()
                    tela_atual = "JOGO"
            elif tela_atual == "JOGO":
                if modo_vs_ia and turno == PRETO: continue
                tam_casa = LARGURA_JANELA // 8
                grid_x, grid_y = mx // tam_casa, 7 - (my // tam_casa)
                if not dentro_do_tabuleiro(grid_x, grid_y): continue
                moveu = False
                for mx_p, my_p in movimentos_possiveis:
                    if mx_p == grid_x and my_p == grid_y:
                        realizar_movimento(sel_x, sel_y, grid_x, grid_y)
                        moveu = True
                        if modo_vs_ia and tela_atual == "JOGO": pygame.time.set_timer(EVENTO_IA, 150, 1)
                        break
                if not moveu:
                    peca = tabuleiro[grid_y][grid_x]
                    if peca != VAZIO and ((turno == BRANCO and peca > 0) or (turno == PRETO and peca < 0)):
                        sel_x, sel_y = grid_x, grid_y
                        movimentos_possiveis = gerar_movimentos(sel_x, sel_y)
                    else:
                        sel_x, sel_y = -1, -1
                        movimentos_possiveis.clear()

    if tela_atual == "MENU":
        txt_t = fonte_titulo.render("JOGO DE XADREZ", True, BRANCO_RGB)
        TELA.blit(txt_t, (LARGURA_JANELA//2 - txt_t.get_width()//2, 100))
        pygame.draw.rect(TELA, VERDE_BOTAO, (200, 250, 200, 50))
        txt_1 = fonte_botoes.render("1 JOGADOR (VS IA)", True, BRANCO_RGB)
        TELA.blit(txt_1, (LARGURA_JANELA//2 - txt_1.get_width()//2, 265))
        pygame.draw.rect(TELA, AZUL_BOTAO, (200, 350, 200, 50))
        txt_2 = fonte_botoes.render("2 JOGADORES", True, BRANCO_RGB)
        TELA.blit(txt_2, (LARGURA_JANELA//2 - txt_2.get_width()//2, 365))
        txt_h = fonte_ajuda.render("BACKSPACE: Voltar ao Hub  |  ESC: Sair", True, (150, 150, 150))
        TELA.blit(txt_h, (LARGURA_JANELA//2 - txt_h.get_width()//2, 550))
    elif tela_atual == "GAME_OVER":
        msg = "BRANCAS VENCERAM!" if vencedor == BRANCO else "PRETAS VENCERAM!"
        txt_v = fonte_titulo.render(msg, True, BRANCO_RGB)
        txt_vol = fonte_botoes.render("Pressione ESPACO para voltar", True, BRANCO_RGB)
        TELA.blit(txt_v, (LARGURA_JANELA//2 - txt_v.get_width()//2, 250))
        TELA.blit(txt_vol, (LARGURA_JANELA//2 - txt_vol.get_width()//2, 300))
    elif tela_atual == "JOGO":
        tam_casa = LARGURA_JANELA // 8
        for y in range(8):
            for x in range(8):
                claro = (x + y) % 2 == 0
                cor_c = MARROM_CLARO if claro else MARROM_ESCURO
                for mx_p, my_p in movimentos_possiveis:
                    if mx_p == x and my_p == y:
                        cor_c = VERDE_CLARO
                        break
                px, py_t = x * tam_casa, (7 - y) * tam_casa 
                pygame.draw.rect(TELA, cor_c, (px, py_t, tam_casa, tam_casa))
                p = tabuleiro[y][x]
                if p != VAZIO: TELA.blit(IMAGENS[p], (px, py_t))

    pygame.display.flip()
    CLOCK.tick(60)