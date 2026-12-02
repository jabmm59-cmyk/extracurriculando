import pygame as p

#Inicia o jogo
p.init()

#Configurações da tela
TELA_X = 800
TELA_Y = 600

#A tela em si
TELA = p.display.set_mode((TELA_X, TELA_Y))

#Jogador
PLAYER = p.Rect((300, 250, 50, 50))

#Loop pra rodar o game
RUN_TMP = True
while RUN_TMP:
    p.draw.rect(TELA, (255, 0, 0), PLAYER) #Mostra a tela e o jogador
    
    key = p.key.get_pressed()
    if key[p.K_a] == True:
        PLAYER.move_ip(-1, 0)
    elif key[p.K_d] == True:
        PLAYER.move_ip(1, 0)
    elif key[p.K_w] == True:
        PLAYER.move_ip(0, -1)
    elif key[p.K_s] == True:
        PLAYER.move_ip(0, 1)
    for event in p.event.get():
        if event.type == p.QUIT: #Fecha o jogo apertando o X da janela
            RUN_TMP = False

    p.display.update() #Atualiza a tela para que eles apareçam

p.quit() #Termina o jogo