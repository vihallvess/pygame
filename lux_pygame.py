import pygame
pygame.init()
largura = 1000
altura = 200
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Exemplo com Pygame")
rodando = True 
while rodando: 
    for evento in pyame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False 

      tela.fill((255, 255, 255))

            #Aqui voce desenha os elementos graficos 
            pygame.display.update()

   pygame.quit()          