import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

    # Initialize pygame
    pygame.init()
    screen = pygame.display.set_mode([SCREEN_WIDTH, SCREEN_HEIGHT])
    clock = pygame.time.Clock()
    dt = 0.0
    player_object = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # Create Game Loop
    while True:
        # Log game state
        log_state()
        # Check for players input
        # start processing pygame event queue
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        pygame.Surface.fill(screen, "black")
        player_object.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60) / 1000
        player_object.update(dt)
        # print(dt)

if __name__ == "__main__":
    main()
