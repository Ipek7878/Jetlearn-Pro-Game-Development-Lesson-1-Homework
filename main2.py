import pygame

pygame.init()

screen=pygame.display.set_mode((800,800))

black=(0,0,0)
white=(255,255,255)
red=(255,0,0)
green=(0,255,0)
blue=(0,0,255)

screen.fill('yellow')

class Circle():
    def __init__(self,color,center,radius):
        self.screen=screen
        self.color=color
        self.center=center
        self.radius=radius
        
    
    def draw_circle(self):
       self.circle_draw=pygame.draw.circle(self.screen,self.color,self.center,self.radius)


blueCircle= Circle(blue,(50,50),150)
blueCircle.draw_circle()

whiteCircle= Circle(white,(500,450),80)
whiteCircle.draw_circle()

greenCircle= Circle(green,(400,200),100)
greenCircle.draw_circle()

redCircle= Circle(red,(200,600),50)
redCircle.draw_circle()


while True:
    pygame.display.update()
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
