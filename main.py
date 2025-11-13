import pygame

print("Setup Pygame Start")
pygame.init()
window = pygame.display.set_mode((800, 600))
print("Setup end")

print("Loop Pygame Start")
while True:
    #Check for all event
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #Close window
            quit() #End pygame