import pygame
import sys
import random

# Inicialização
pygame.init()

# --- CONFIGURAÇÕES ---
LARGURA_JANELA = 800
ALTURA_JANELA = 400

# Alteração aqui: Ativa a tela cheia com redimensionamento automático (responsivo)
TELA = pygame.display.set_mode((LARGURA_JANELA, ALTURA_JANELA), pygame.FULLSCREEN | pygame.SCALED)

pygame.display.set_caption("Ping Pong - Python")
CLOCK = pygame.time.Clock()

# Cores
PRETO = (25, 25, 25)
BRANCO = (255, 255, 255)
CINZA = (150, 150, 150)
AZUL_CLARO = (127, 204, 255)
AMARELO = (255, 255, 0)
VERMELHO_CLARO = (255, 127, 127)
VERDE_CLARO = (127, 255, 127)

# Fontes
fonte_titulo = pygame.font.SysFont("timesnewroman", 32)
fonte_padrao = pygame.font.SysFont("helvetica", 24)
fonte_pequena = pygame.font.SysFont("helvetica", 16)

# Estados
TELA_ATUAL = "MENU"
NUMERO_JOGADORES = 1
VENCEDOR = 0
NIVEL_DIFICULDADE = 1  
fps_jogo = 60

# Variáveis do Jogo
bola_x, bola_y = 0.0, 0.0
bola_vel_x, bola_vel_y = 0.0, 0.0
tam_bola = 10

p1_y, p2_y = 0.0, 0.0
tam_raquete_x, tam_raquete_y = 10, 80
vel_raquete = 15
vel_cpu = 4.0  

placar1 = 0
placar2 = 0
contador_rebatidas = 0

# --- LÓGICA ---
def resetar_bola(direcao=1):
    global bola_x, bola_y, bola_vel_x, bola_vel_y, contador_rebatidas
    bola_x = LARGURA_JANELA / 2 - tam_bola / 2
    bola_y = ALTURA_JANELA / 2 - tam_bola / 2
    bola_vel_x = 5 * direcao 
    bola_vel_y = 3 if random.randint(0, 1) == 0 else -3
    contador_rebatidas = 0

def resetar_jogo():
    global p1_y, p2_y, placar1, placar2, TELA_ATUAL
    p1_y = ALTURA_JANELA / 2 - tam_raquete_y / 2
    p2_y = ALTURA_JANELA / 2 - tam_raquete_y / 2
    placar1 = 0
    placar2 = 0
    resetar_bola(-1) 
    TELA_ATUAL = "JOGO"

def verificar_vitoria():
    global VENCEDOR, TELA_ATUAL
    diferenca = abs(placar1 - placar2)
    if (placar1 >= 5 or placar2 >= 5) and diferenca >= 2:
        VENCEDOR = 1 if placar1 > placar2 else 2
        TELA_ATUAL = "FIM_DE_JOGO"

def movimento_ia(raquete):
    global p1_y, p2_y
    
    if NIVEL_DIFICULDADE == 1:
        margem = 75
    elif NIVEL_DIFICULDADE == 2:
        margem = 50
    elif NIVEL_DIFICULDADE == 3:
        margem = 25
    else:
        margem = 0 
        
    if raquete == 1 and bola_vel_x < 0:
        centro_p1 = p1_y + tam_raquete_y / 2
        if centro_p1 < bola_y - margem:
            p1_y += vel_cpu
        elif centro_p1 > bola_y + margem:
            p1_y -= vel_cpu
            
        if p1_y < 0: p1_y = 0
        if p1_y > ALTURA_JANELA - tam_raquete_y: p1_y = ALTURA_JANELA - tam_raquete_y

    elif raquete == 2 and bola_vel_x > 0:
        centro_p2 = p2_y + tam_raquete_y / 2
        if centro_p2 < bola_y - margem:
            p2_y += vel_cpu
        elif centro_p2 > bola_y + margem:
            p2_y -= vel_cpu
            
        if p2_y < 0: p2_y = 0
        if p2_y > ALTURA_JANELA - tam_raquete_y: p2_y = ALTURA_JANELA - tam_raquete_y

# --- LOOP PRINCIPAL ---
while True:
    TELA.fill(PRETO)
    teclas = pygame.key.get_pressed()

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            
            # --- NOVA FUNÇÃO: Voltar ao Menu ---
            elif evento.key == pygame.K_BACKSPACE:
                TELA_ATUAL = "MENU"
                
            if TELA_ATUAL == "MENU":
                if evento.key == pygame.K_1:
                    NIVEL_DIFICULDADE = 1
                    vel_cpu = 4.0
                elif evento.key == pygame.K_2:
                    NIVEL_DIFICULDADE = 2
                    vel_cpu = 6.0
                elif evento.key == pygame.K_3:
                    NIVEL_DIFICULDADE = 3
                    vel_cpu = 8.5
                elif evento.key == pygame.K_4:
                    NIVEL_DIFICULDADE = 4
                    vel_cpu = 15.0
                
                elif evento.key == pygame.K_s:
                    NUMERO_JOGADORES = 1
                    fps_jogo = 60
                    resetar_jogo()
                elif evento.key == pygame.K_m:
                    NUMERO_JOGADORES = 2
                    fps_jogo = 60
                    resetar_jogo()
                elif evento.key == pygame.K_e:
                    NUMERO_JOGADORES = 0
                    NIVEL_DIFICULDADE = 4 
                    vel_cpu = 15.0      
                    fps_jogo = 250      
                    resetar_jogo()
                    
            elif TELA_ATUAL == "FIM_DE_JOGO":
                if evento.key == pygame.K_SPACE:
                    TELA_ATUAL = "MENU"

    if TELA_ATUAL == "MENU":
        nomes_niveis = {1: "Fácil", 2: "Médio", 3: "Difícil", 4: "Impossível"}
        texto_menu_diff = f"Dificuldade Atual (Teclas 1-4): {nomes_niveis[NIVEL_DIFICULDADE]}"
        
        txt_titulo = fonte_titulo.render("PING PONG", True, BRANCO)
        txt_diff = fonte_padrao.render(texto_menu_diff, True, AMARELO)
        txt_jogar = fonte_padrao.render("Pressione 'S' para Iniciar (1 Jogador)", True, AZUL_CLARO)
        txt_2j = fonte_padrao.render("Pressione 'M' para Multi jogador (2 Jogadores)", True, AZUL_CLARO)
        txt_espc = fonte_padrao.render("Pressione 'E' para Modo Espectador (IA vs IA)", True, VERMELHO_CLARO)
        txt_regra = fonte_pequena.render("Vence quem fizer 5 (dif. 2 pontos) | ESC para Sair", True, CINZA)

        TELA.blit(txt_titulo, (LARGURA_JANELA//2 - txt_titulo.get_width()//2, ALTURA_JANELA//2 - 120))
        TELA.blit(txt_diff, (LARGURA_JANELA//2 - txt_diff.get_width()//2, ALTURA_JANELA//2 - 40))
        TELA.blit(txt_jogar, (LARGURA_JANELA//2 - txt_jogar.get_width()//2, ALTURA_JANELA//2 + 10))
        TELA.blit(txt_2j, (LARGURA_JANELA//2 - txt_2j.get_width()//2, ALTURA_JANELA//2 + 50))
        TELA.blit(txt_espc, (LARGURA_JANELA//2 - txt_espc.get_width()//2, ALTURA_JANELA//2 + 90))
        TELA.blit(txt_regra, (LARGURA_JANELA//2 - txt_regra.get_width()//2, ALTURA_JANELA//2 + 140))

    elif TELA_ATUAL == "FIM_DE_JOGO":
        txt_vit = f"JOGADOR {VENCEDOR} VENCEU!"
        render_vit = fonte_titulo.render(txt_vit, True, AMARELO)
        txt_placar = fonte_padrao.render(f"Placar Final: {placar1} - {placar2}", True, BRANCO)
        txt_voltar = fonte_pequena.render("Pressione ESPACO para voltar ao menu", True, CINZA)

        TELA.blit(render_vit, (LARGURA_JANELA//2 - render_vit.get_width()//2, ALTURA_JANELA//2 - 60))
        TELA.blit(txt_placar, (LARGURA_JANELA//2 - txt_placar.get_width()//2, ALTURA_JANELA//2))
        TELA.blit(txt_voltar, (LARGURA_JANELA//2 - txt_voltar.get_width()//2, ALTURA_JANELA//2 + 60))

    elif TELA_ATUAL == "JOGO":
        # --- 1. MOVIMENTO ---
        if NUMERO_JOGADORES == 1:
            movimento_ia(1)
            if (teclas[pygame.K_UP] or teclas[pygame.K_w]) and p2_y > 0:
                p2_y -= vel_raquete
            if (teclas[pygame.K_DOWN] or teclas[pygame.K_s]) and p2_y < ALTURA_JANELA - tam_raquete_y:
                p2_y += vel_raquete
        elif NUMERO_JOGADORES == 2:
            if teclas[pygame.K_w] and p1_y > 0:
                p1_y -= vel_raquete
            if teclas[pygame.K_s] and p1_y < ALTURA_JANELA - tam_raquete_y:
                p1_y += vel_raquete
            if teclas[pygame.K_UP] and p2_y > 0:
                p2_y -= vel_raquete
            if teclas[pygame.K_DOWN] and p2_y < ALTURA_JANELA - tam_raquete_y:
                p2_y += vel_raquete
        elif NUMERO_JOGADORES == 0:
            movimento_ia(1) 
            movimento_ia(2) 

        # --- 2. FÍSICA E COLISÃO ---
        bola_x += bola_vel_x
        bola_y += bola_vel_y

        if bola_y <= 0 or bola_y + tam_bola >= ALTURA_JANELA:
            bola_vel_y *= -1

        if (bola_x <= 30 + tam_raquete_x and bola_x >= 10 and 
            bola_y + tam_bola >= p1_y and bola_y <= p1_y + tam_raquete_y):
            bola_vel_x *= -1
            bola_x = 30 + tam_raquete_x + 2 
            
            contador_rebatidas += 1
            if contador_rebatidas % 2 == 0:
                bola_vel_x *= 1.15
                bola_vel_y *= 1.15

        if (bola_x + tam_bola >= LARGURA_JANELA - 30 - tam_raquete_x and 
            bola_x + tam_bola <= LARGURA_JANELA - 10 and 
            bola_y + tam_bola >= p2_y and bola_y <= p2_y + tam_raquete_y):
            bola_vel_x *= -1
            bola_x = LARGURA_JANELA - 30 - tam_raquete_x - tam_bola - 2 
            
            contador_rebatidas += 1
            if contador_rebatidas % 2 == 0:
                bola_vel_x *= 1.15
                bola_vel_y *= 1.15

        # --- 3. PONTUAÇÃO ---
        if NUMERO_JOGADORES == 0:
            if bola_x < 0:
                placar2 += 1
                resetar_bola(1) 
            elif bola_x > LARGURA_JANELA:
                placar1 += 1
                resetar_bola(-1)
        else:
            if bola_x < 0:
                placar2 += 1
                verificar_vitoria()
                resetar_bola(1) 
            elif bola_x > LARGURA_JANELA:
                placar1 += 1
                verificar_vitoria()
                resetar_bola(-1) 

        # --- DESENHO EM JOGO ---
        pygame.draw.rect(TELA, CINZA, (LARGURA_JANELA//2 - 1, 0, 2, ALTURA_JANELA))

        txt_p1 = fonte_titulo.render(str(placar1), True, BRANCO)
        txt_p2 = fonte_titulo.render(str(placar2), True, BRANCO)
        TELA.blit(txt_p1, (LARGURA_JANELA//2 - 60, 30))
        TELA.blit(txt_p2, (LARGURA_JANELA//2 + 40, 30))

        # --- NOVA PARTE: Aviso no Modo Espectador ---
        if NUMERO_JOGADORES == 0:
            txt_aviso = fonte_padrao.render("Pressione Backspace para voltar ao menu", True, BRANCO)
            txt_aviso.set_alpha(100) # Opacidade em ~40% para não atrapalhar
            TELA.blit(txt_aviso, (LARGURA_JANELA//2 - txt_aviso.get_width()//2, ALTURA_JANELA//2 - txt_aviso.get_height()//2))

        cor_p1 = VERMELHO_CLARO if NUMERO_JOGADORES == 1 else BRANCO
        cor_p2 = VERDE_CLARO if NUMERO_JOGADORES == 1 else BRANCO
        
        pygame.draw.rect(TELA, cor_p1, (30, p1_y, tam_raquete_x, tam_raquete_y))
        pygame.draw.rect(TELA, cor_p2, (LARGURA_JANELA - 30 - tam_raquete_x, p2_y, tam_raquete_x, tam_raquete_y))
        pygame.draw.rect(TELA, BRANCO, (bola_x, bola_y, tam_bola, tam_bola))

    pygame.display.flip()
    CLOCK.tick(fps_jogo)