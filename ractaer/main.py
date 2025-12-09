import pygame
pygame.init()


screen=pygame.display.set_mode((750,750))
screen.fill("black")



class rectangle():
    def __init__(self,color,dimension):
        self.rect_surface=screen
        self.rect_color=color
        self.rect_dimesion=dimension

    def draw(self):
        self.rect_draw=pygame.draw.rect(self.rect_surface,self.rect_color,self.rect_dimesion)


greenRect=rectangle((0,255,0),(50,10,300,200))
greenRect.draw()
pygame.display.update()

redRect=rectangle((255,0,0),(500,500,200,400))
redRect.draw()
pygame.display.update()

blueSquare=rectangle((0,0,255), (500,100,150,150))
blueSquare.draw()
pygame.display.update()



running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False


pygame.quit()
    