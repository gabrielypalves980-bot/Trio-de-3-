import pygame, random

pygame.init()

tela = pygame.display.set_mode((400, 400)) 
relogio =  pygame.time.Clock()

player = pygame.Rect(200, 200, 30, 30)

alvo = pygame.Rect(random.randint(0, 370), random.randint(0, 370), 30, 30)

while True: 
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            exit()

    teclas = pygame.key.get_pressed()
    
    if teclas[pygame.K_LEFT]:
        player.x -= 5
    if teclas[pygame.K_RIGHT]:
        player.x += 5
    if teclas[pygame.K_UP]:
        player.y -= 5
    if teclas[pygame.K_DOWN]:
        player.y += 5

    if player.colliderect(alvo):
        alvo.x = random.randint(0, 370)
        alvo.y = random.randint(0, 370)

    tela.fill((24, 1, 25))
    pygame.draw.rect(tela, (11, 60, 208), player)
    pygame.draw.rect(tela, (70, 60, 208), alvo)
    pygame.display.update()

    relogio.tick(60)

    