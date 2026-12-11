
import pygame

# ==========================================
# INICIO
# ==========================================

pygame.init()

# ==========================================
# TELA
# ==========================================

TELA_X = 900
TELA_Y = 600

TELA = pygame.display.set_mode((TELA_X, TELA_Y))

pygame.display.set_caption("JOGO_TESTE")

clock = pygame.time.Clock()

# ==========================================
# IMAGENS
# ==========================================

PF_TMP = pygame.image.load(
    "images/back.jpeg"
).convert()

PF_TMP = pygame.transform.scale(
    PF_TMP, (TELA_X, TELA_Y)
)

# ==========================================
# SPRITE SHEET
# ==========================================

SPRITE = pygame.image.load(
    "assets/personagem/spritesheet.png"
).convert_alpha()

TAM_FRAME = 32
TAM_PERSONAGEM = 100

def carregar_animacao(linha, quantidade):

    frames = []

    for i in range(quantidade):

        frame = SPRITE.subsurface(
            (i * TAM_FRAME, linha * TAM_FRAME,
             TAM_FRAME, TAM_FRAME)
        )

        frame = pygame.transform.scale(
            frame, (TAM_PERSONAGEM, TAM_PERSONAGEM)
        )

        frames.append(frame)

    return frames


# ANIMACOES

WALK = carregar_animacao(0, 6)
JUMP = carregar_animacao(1, 3)
FALL = carregar_animacao(2, 3)

# ==========================================
# PERSONAGEM
# ==========================================

ANIMACAO = WALK

ANIM_FRAME = 0
ANIM_TIMER = 0
ANIM_VEL = 100  # Milissegundos por frame

DIRECAO = 1

P_TMP = WALK[0]

fl_Y = 500

rect = P_TMP.get_rect(
    midbottom=(200, fl_Y)
)

# ==========================================
# FISICA
# ==========================================

V_X = 0
V_Y = 0

V_A = 5
SOUND_CHECK = 0.8

FR_PULO = -15

IN_FL = True

# ==========================================
# LOOP
# ==========================================

LOOP = True

while LOOP:

    DT = clock.tick(60)

    # ======================================
    # EVENTOS
    # ======================================

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            LOOP = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_SPACE and IN_FL:

                V_Y = FR_PULO
                IN_FL = False

    # ======================================
    # MOVIMENTACAO
    # ======================================

    key = pygame.key.get_pressed()

    V_X = 0

    if key[pygame.K_LEFT] or key[pygame.K_a]:
        V_X = -V_A
        DIRECAO = -1

    if key[pygame.K_RIGHT] or key[pygame.K_d]:
        V_X = V_A
        DIRECAO = 1

    rect.x += V_X

    rect.x = max(
        0,
        min(rect.x, TELA_X - rect.width)
    )

    # ======================================
    # GRAVIDADE
    # ======================================

    V_Y += SOUND_CHECK
    rect.y += V_Y

    # ======================================
    # COLISAO COM O CHAO
    # ======================================

    if rect.bottom >= fl_Y:

        rect.bottom = fl_Y

        V_Y = 0
        IN_FL = True

    # ======================================
    # LIMITE SUPERIOR
    # ======================================

    if rect.top < 0:

        rect.top = 0
        V_Y = 0

    # ======================================
    # ESCOLHER ANIMACAO
    # ======================================

    if not IN_FL:

        if V_Y < 0:
            NOVA_ANIMACAO = JUMP

        else:
            NOVA_ANIMACAO = FALL

    elif V_X != 0:

        NOVA_ANIMACAO = WALK

    else:

        NOVA_ANIMACAO = WALK

    # ======================================
    # ATUALIZAR ANIMACAO
    # ======================================

    if NOVA_ANIMACAO != ANIMACAO:

        ANIMACAO = NOVA_ANIMACAO
        ANIM_FRAME = 0
        ANIM_TIMER = 0

    else:

        ANIM_TIMER += DT

        if ANIM_TIMER >= ANIM_VEL:

            ANIM_TIMER = 0

            ANIM_FRAME += 1

            if ANIM_FRAME >= len(ANIMACAO):

                if ANIMACAO == WALK:
                    ANIM_FRAME = 0

                else:
                    ANIM_FRAME = len(ANIMACAO) - 1

    # ======================================
    # DIRECAO DO PERSONAGEM
    # ======================================

    P_TMP = ANIMACAO[ANIM_FRAME]

    if DIRECAO == -1:

        P_TMP = pygame.transform.flip(
            P_TMP, True, False
        )

    # ======================================
    # DESENHO
    # ======================================

    TELA.blit(PF_TMP, (0, 0))

    pygame.draw.line(
        TELA,
        (120, 200, 120),
        (0, fl_Y),
        (TELA_X, fl_Y),
        4
    )

    TELA.blit(P_TMP, rect)

    pygame.display.flip()

# ==========================================
# FINAL
# ==========================================

pygame.quit()
