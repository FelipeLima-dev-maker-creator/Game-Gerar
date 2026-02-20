import pygame
import random
import sys

# --- PALETA DE CORES GERAR (HEX para RGB) ---
COR_PRIMARIA = (25, 30, 107)    # #191e6b (Azul Profundo)
COR_SECUNDARIA = (174, 37, 117)  # #ae2575 (Vinho/Magenta)
COR_DESTAQUE = (245, 144, 51)   # #f59033 (Laranja)
COR_SUCESSO = (23, 178, 164)    # #17b2a4 (Turquesa)

# Cores de suporte
BRANCO = (255, 255, 255)
PRETO = (30, 30, 30)
FUNDO_SUAVE = (240, 242, 245)

class Problema:
    def __init__(self, titulo, descricao, opcao_a, opcao_b):
        self.titulo = titulo
        self.descricao = descricao
        self.opcao_a = opcao_a
        self.opcao_b = opcao_b

# Banco de dados de situações
situacoes = [
    Problema("Inovação Aberta", "Uma startup propôs uma parceria tecnológica.",
             {"txt": "Aceitar (Foco Futuro)", "efeitos": {"produtividade": 3, "cooperacao": 1, "clima": -1}},
             {"txt": "Recusar (Estabilidade)", "efeitos": {"clima": -2, "produtividade": 0}}),
    
    Problema("Semana de 4 Dias", "A equipe está exausta e pede flexibilidade.",
             {"txt": "Implementar Teste", "efeitos": {"clima": 3, "cooperacao": 2, "produtividade": -1}},
             {"txt": "Manter Horário", "efeitos": {"produtividade": 1, "clima": -1}}),
    
    Problema("Cultura de Erro", "Um erro operacional gerou prejuízo médio.",
             {"txt": "Apoiar e Aprender", "efeitos": {"clima": 2, "cooperacao": 2, "produtividade": 0}},
             {"txt": "Punição Rigorosa", "efeitos": {"produtividade": 2, "clima": -3}}),

    Problema("Cultura de Erro", "Um colaborador está triste e sua produtividade caiiu",
             {"txt": "Conversarr com esse colaborador", "efeitos": {"clima": 2, "cooperacao": 4, "produtividade": 0}},
             {"txt": "Cobrar a falta de proodutividade", "efeitos": {"produtividade": 2,"cooperacao": -4, "clima": -3}}),

]

pygame.init()
LARGURA, ALTURA = 1000, 1000
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Operação Virada 360° - GERAR")

# Fontes
fonte_tit = pygame.font.SysFont("arial", 32, bold=True)
fonte_txt = pygame.font.SysFont("arial", 22)
fonte_card = pygame.font.SysFont("arial", 20, bold=True)
fonte_barra = pygame.font.SysFont("arial", 18, bold=True)

stats = {"clima": 5, "produtividade": 5, "cooperacao": 5}
problema_atual = random.choice(situacoes)
jogo_ativo = True
mensagem_final = ""
bonus_ativo = False

def desenhar_fundo_gerar():
    # 1. Preenche a tela com a cor de fundo sólida
    tela.fill(FUNDO_SUAVE)
    
    # --- O CÓDIGO DO QUADRICULADO FOI REMOVIDO DAQUI ---

    # 2. Círculo Central da Logo
    cx, cy = LARGURA // 2, ALTURA // 2 - 80
    pygame.draw.circle(tela, BRANCO, (cx, cy), 125)
    pygame.draw.circle(tela, COR_PRIMARIA, (cx, cy), 125, 6) 
    
    # 3. Carregar e exibir a logo
    try:
        logo_img = pygame.image.load("GERARR.png")
        logo_img = pygame.transform.smoothscale(logo_img, (160, 160))
        tela.blit(logo_img, (cx - logo_img.get_width()//2, cy - logo_img.get_height()//2))
    except:
        lbl_gerar = fonte_tit.render("GERAR", True, COR_PRIMARIA)
        tela.blit(lbl_gerar, (cx - lbl_gerar.get_width()//2, cy - 20))

def desenhar_barras():
    cx, cy = LARGURA // 2, ALTURA // 2 + 100
    # Configuração: Nome, Chave, Cor, Offset Y
    configs = [
        ("🔥 CLIMA ORGANIZACIONAL", "clima", COR_SECUNDARIA, -20),
        ("⚙️ PRODUTIVIDADE", "produtividade", COR_PRIMARIA, 40),
        ("🤝 COOPERAÇÃO", "cooperacao", COR_SUCESSO, 100)
    ]
    
    for nome, chave, cor, y_off in configs:
        val = stats[chave]
        lbl = fonte_barra.render(nome, True, PRETO)
        tela.blit(lbl, (cx - 150, cy + y_off - 25))
        
        # Fundo da barra
        pygame.draw.rect(tela, (210, 210, 215), (cx - 150, cy + y_off, 300, 28), border_radius=6)
        # Preenchimento com a cor da paleta
        largura_val = (val / 10) * 300
        pygame.draw.rect(tela, cor, (cx - 150, cy + y_off, largura_val, 28), border_radius=6)
        # Borda
        pygame.draw.rect(tela, COR_PRIMARIA, (cx - 150, cy + y_off, 300, 28), 2, border_radius=6)
        
        txt_val = fonte_barra.render(f"{val}/10", True, PRETO)
        tela.blit(txt_val, (cx + 160, cy + y_off + 2))

def desenhar_interface_decisao():
    # Caixa de Problema (Usando o Laranja GERAR)
    caixa_prob = pygame.Rect(150, 40, 700, 120)
    pygame.draw.rect(tela, BRANCO, caixa_prob, border_radius=15)
    pygame.draw.rect(tela, COR_DESTAQUE, caixa_prob, 4, border_radius=15)
    
    tit = fonte_tit.render(problema_atual.titulo, True, COR_DESTAQUE)
    desc = fonte_txt.render(problema_atual.descricao, True, PRETO)
    tela.blit(tit, (LARGURA//2 - tit.get_width()//2, 55))
    tela.blit(desc, (LARGURA//2 - desc.get_width()//2, 105))

    # Cards de Opção
    rect_a = pygame.Rect(80, 820, 400, 140)
    rect_b = pygame.Rect(520, 820, 400, 140)
    
    # Card A - Azul Profundo
    pygame.draw.rect(tela, BRANCO, rect_a, border_radius=15)
    pygame.draw.rect(tela, COR_PRIMARIA, rect_a, 4, border_radius=15)
    tela.blit(fonte_card.render("DECISÃO A:", True, COR_PRIMARIA), (rect_a.x + 20, rect_a.y + 15))
    
    # Card B - Turquesa Sucesso
    pygame.draw.rect(tela, BRANCO, rect_b, border_radius=15)
    pygame.draw.rect(tela, COR_SUCESSO, rect_b, 4, border_radius=15)
    tela.blit(fonte_card.render("DECISÃO B:", True, COR_SUCESSO), (rect_b.x + 20, rect_b.y + 15))

    # Textos das opções
    txt_a = fonte_txt.render(problema_atual.opcao_a["txt"], True, PRETO)
    txt_b = fonte_txt.render(problema_atual.opcao_b["txt"], True, PRETO)
    tela.blit(txt_a, (rect_a.x + 20, rect_a.y + 65))
    tela.blit(txt_b, (rect_b.x + 20, rect_b.y + 65))
    
    return rect_a, rect_b

def aplicar_escolha(opcao):
    global problema_atual, jogo_ativo, mensagem_final
    for k, v in opcao["efeitos"].items():
        stats[k] = max(0, min(10, stats[k] + v))
    
    if any(v <= 0 for v in stats.values()):
        jogo_ativo = False
        mensagem_final = "CRISE NA GESTÃO! Revisar estratégia."
    elif all(v >= 8 for v in stats.values()):
        jogo_ativo = False
        mensagem_final = "🏆 EXCELÊNCIA ALCANÇADA - PADRÃO GERAR!"
    else:
        problema_atual = random.choice(situacoes)

relogio = pygame.time.Clock()

while True:
    desenhar_fundo_gerar()

    if jogo_ativo:
        desenhar_barras()
        card_a, card_b = desenhar_interface_decisao()

        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if card_a.collidepoint(evento.pos):
                    aplicar_escolha(problema_atual.opcao_a)
                elif card_b.collidepoint(evento.pos):
                    aplicar_escolha(problema_atual.opcao_b)
    else:
        # Fim de jogo com cores da marca
        overlay = pygame.Surface((LARGURA, ALTURA), pygame.SRCALPHA)
        overlay.fill((25, 30, 107, 220)) # Overlay Azul GERAR transparente
        tela.blit(overlay, (0,0))
        
        txt_fim = fonte_tit.render(mensagem_final, True, BRANCO)
        tela.blit(txt_fim, (LARGURA//2 - txt_fim.get_width()//2, ALTURA//2))
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT or evento.type == pygame.KEYDOWN:
                pygame.quit(); sys.exit()

    pygame.display.flip()
    relogio.tick(60)