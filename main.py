import pygame
pygame.init()
screen=pygame.display.set_mode((500,400))
pygame.display.set_caption("BLUE PONY CLUB")
pygame.draw.rect(screen,(0,125,255),pygame.Rect(120,40,80,100))
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    pygame.display.flip()
pygame.quit()

