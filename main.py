import sys
import pygame
import math
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def kill_all(group):
    for i in group:
        i.kill()

def main():
    pygame.init()
    
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    dt = 0

    gametime = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (updatable, drawable, asteroids)
    AsteroidField.containers = (updatable)
    Shot.containers = (updatable, drawable, shots)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroidField = AsteroidField()

    font = pygame.freetype.SysFont("Arial", 24)

    game_runnning = True

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill((0,0,0))

        if game_runnning:
            font.render_to(screen, (5, 5), f"Lives: {player.lives}", "white")
            font.render_to(screen, (SCREEN_WIDTH - 120, 5), f"Score: {player.score}", "white")
            font.render_to(screen, (SCREEN_WIDTH / 2, 5), f"{math.floor(gametime)}", "white")

            updatable.update(dt)

            for a in asteroids:
                if a.isColliding(player):
                    if player.lives > 0:
                        player.trigger_death()
                        break
                    else:
                        game_runnning = False

                for s in shots:
                    if a.isColliding(s):
                        player.score += 1
                        a.split()
                        s.kill()

            for d in drawable:
                d.draw(screen)

            if player.dead:
                asteroidField.kill()
                kill_all(asteroids)
                kill_all(shots)
            else:
                if not asteroidField.alive():
                    asteroidField = AsteroidField()
                gametime += clock.get_time() / 1000

        else:
            rect1 = font.get_rect("FINAL SCORE:")
            rect2 = font.get_rect(f"{player.score} + {math.floor(gametime)} = {player.score + math.floor(gametime)}")

            font.render_to(screen, (SCREEN_WIDTH / 2 - rect1.width / 2, SCREEN_HEIGHT / 2 - 24), "FINAL SCORE:", "white")
            font.render_to(screen, (SCREEN_WIDTH / 2 - rect2.width / 2, SCREEN_HEIGHT / 2), f"{player.score} + {math.floor(gametime)} = {player.score + math.floor(gametime)}", "white")

        pygame.display.flip()

        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
