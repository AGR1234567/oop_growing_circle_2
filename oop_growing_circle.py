import pygame
pygame.init()

screen=pygame.display.set_mode((600, 600))
screen.fill('white')
pygame.display.update()

class Circle:
    def __init__(self, color, position, radius, width):
        self.position=position
        self.radius=radius
        self.color=color
        self.width=width
        self.screen=screen
    
    def draw(self):
        self.circle_draw=pygame.draw.circle(self.screen, self.color, self.position, self.radius, self.width)
    
    def grow(self, r):
        self.radius += r
        self.circle_draw=pygame.draw.circle(self.screen, self.color, self.position, self.radius, self.width)


circle1=Circle('red', (100, 100), 50, 0)

while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            run=False
            pygame.quit()
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            screen.fill('white')
            circle1.draw()
            pygame.display.update()
        elif event.type == pygame.MOUSEBUTTONUP:
            screen.fill('white')
            circle1.grow(20)
            pygame.display.update()