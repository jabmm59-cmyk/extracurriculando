import pygame

#INICIO
pygame.init()

#TELA
TELA_X = 900
TELA_Y = 600
TELA = pygame.display.set_mode((TELA_X, TELA_Y))

#PERSONAGEM, FUNDO, E TITULO
pygame.display.set_caption("JOGO_TESTE")
clock = pygame.time.Clock()

P_TMP = pygame.image.load("irktmp.png").convert_alpha()
P_TMP = pygame.transform.scale(P_TMP, (100, 100))

PF_TMP = pygame.image.load("fvsah.jpeg").convert()
PF_TMP = pygame.transform.scale(PF_TMP, (TELA_X, TELA_Y))

#FISICA, ANDAR, GRAVIDADE
fl_Y = 500
rect = P_TMP.get_rect(midbottom=(200, fl_Y))

V_X = 0
V_Y = 0
V_A = 5
SOUND_CHECK = 9 #Gorrilaz - Gravity
FR_PULO = -15
IN_FL = True

#LOOP
LOOP = True
while LOOP:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            LOOP = False
        if event.type == pygame.K_SPACE and IN_FL:
            V_Y = FR_PULO
            IN_FL = False

    key = pygame.key.get_pressed()
    V_X = 0
    if key[pygame.K_LEFT] or key[pygame.K_a]:
        V_X = -V_A
    if key[pygame.K_RIGHT] or key[pygame.K_d]:
        V_X = V_A

    V_Y += SOUND_CHECK
    rect.y += V_Y

    rect.x += V_X
    rect.x = max(0, min(rect.x, TELA_X - rect.width))

    if rect.bottom >= fl_Y:
        rect.bottom = fl_Y
        V_Y = 0
        IN_FL = True

    if rect.top < 0:
        rect.top = 0
        V_Y = 0

    TELA.fill((35, 40, 55))
    TELA.blit(PF_TMP, (0, 0))
    pygame.draw.line(TELA, (120, 200, 120), (0, fl_Y), (TELA_X, fl_Y), 4)
    TELA.blit(P_TMP, rect)

    pygame.display.flip()
    clock.tick(60)

#FINAL
pygame.quit()