import pygame
from constants import PLAYER_RADIUS
from constants import PLAYER_TURN_SPEED
from constants import PLAYER_SPEED
from constants import PLAYER_SHOOT_SPEED
from constants import PLAYER_SHOOT_COOLDOWN
from constants import DEATH_TIMER
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.starting_pos = (x, y)
        self.rotation = 180
        self.shoot_timer = 0
        self.score = 0
        self.lives = 2
        self.player_color = "white"
        self.dead = False
        self.dead_timer = 0
        self.player_color_alternate_timer = 0

    def update(self, dt):
        if self.dead:
            if self.dead_timer > 0:
                self.dead_timer -= dt
                self.color_flashing(dt)
            else:
                self.change_color("white")
                self.dead_timer = 0
                self.dead = False
        else:
            self.shoot_timer -= dt

            keys = pygame.key.get_pressed()

            if keys[pygame.K_a]:
                    self.rotate(-dt)

            if keys[pygame.K_d]:
                self.rotate(dt)

            if keys[pygame.K_w]:
                self.move(dt)

            if keys[pygame.K_s]:
                self.move(-dt)

            if keys[pygame.K_SPACE] and self.shoot_timer <= 0:
                self.shoot()

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, self.player_color, self.triangle(), 2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    def shoot(self):
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN
        shot = Shot(self.position[0], self.position[1])
        shot.velocity = pygame.Vector2(0,1).rotate(self.rotation)
        shot.velocity *= PLAYER_SHOOT_SPEED

    def trigger_death(self):
        self.position = self.starting_pos
        self.rotation = 180
        self.dead = True
        self.lives -= 1
        self.dead_timer = DEATH_TIMER
        self.player_color_alternate_timer = 0

    def color_flashing(self, dt):
        self.player_color_alternate_timer += dt
        if self.player_color_alternate_timer > 0.2:
            self.player_color_alternate_timer = 0
            if self.player_color == "white":
                self.change_color("black")
            else:
                self.change_color("white")

    def change_color(self, color):
        self.player_color = color