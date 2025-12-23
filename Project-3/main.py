import pygame

def main():
    pygame.init()
    screen_width, screen_height = 500, 500
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption("color changingg sprite")

    #mapping of colors to rgb values
    colors = {
        'red': pygame.Color(255, 0, 0),
        'green': pygame.Color(0, 255, 0),
        'blue': pygame.Color(0, 0, 255),
        'yellow': pygame.Color(255, 255, 0),
        'purple': pygame.Color(128, 0, 128),
        'orange': pygame.Color(255, 165, 0),
        'white': pygame.Color(255, 255, 255),
        'black': pygame.Color(0, 0, 0)
    }
    current_color = 'black'

    x, y =30 , 30
    sprite_width, sprite_height = 60, 60

    clock = pygame.time.Clock()

    done = False        
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        # Handle key presses outside the event loop
        pressed = pygame.key.get_pressed()
        if pressed[pygame.K_LEFT]: x -= 5
        if pressed[pygame.K_RIGHT]: x += 5
        if pressed[pygame.K_UP]: y -= 5
        if pressed[pygame.K_DOWN]: y += 5

        x = min(max(x, 0), screen_width - sprite_width)
        y = min(max(y, 0), screen_height - sprite_height)

        # Change color based on boundary contact
        if x == 0: current_color = colors['blue']
        elif x == screen_width - sprite_width: current_color = colors['yellow']
        elif y == 0: current_color = colors['red']
        elif y == screen_height - sprite_height: current_color = colors['green']
        else: current_color = colors['black']

        screen.fill((255, 255, 255))
        pygame.draw.rect(screen, current_color, pygame.Rect(x, y, sprite_width, sprite_height))
        pygame.display.flip()
        clock.tick(90)
        
    pygame.quit()

if __name__ == "__main__":
    main()