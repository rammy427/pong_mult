import pygame

# Initialize window.
pygame.init()

# screen is a Surface (to render game onto).
# set_mode returns a Surface.
pygame.display.set_caption("Super Tennis")
screen = pygame.display.set_mode((800, 600))
screen_rect = pygame.Rect(0, 0, 800, 600)

clock = pygame.time.Clock()

dt = 0

running = True

class Ball:
    def __init__(self):
        # Set initial size and position of hitbox.
        self.rect = pygame.Rect(0, 0, 16, 16)
        self.rect.center = (400, 300)
        # Set the ball's velocity.
        self.vx = 7
        self.vy = 7
        # Set the ball's sprite.
        self.sprite = pygame.image.load("TennisBallMagenta.png").convert()
        self.sprite.set_colorkey(pygame.Color(255, 0, 255))

    def move(self):
        self.rect.move_ip(self.vx, self.vy)

    def bounce(self) -> None:
        if self.rect.top <= screen_rect.top or self.rect.bottom >= screen_rect.bottom:
            self.vy = -self.vy

    def respawn(self) -> None:
        if self.rect.left <= screen_rect.left or self.rect.right >= screen_rect.right:
            self.rect.center = (400, 300)

    def draw(self) -> None:
        screen.blit(self.sprite, self.rect)

class Paddle:
    # Constructor for racket.
    def __init__(self, x: int, sprite_0_name: str, sprite_1_name: str) -> None:
        # Create hitbox with initial x position.
        self.rect = pygame.Rect(x, 255, 8, 90)
        # Load animation sprites.
        self.sprite_0 = pygame.image.load(sprite_0_name).convert_alpha()
        self.sprite_1 = pygame.image.load(sprite_1_name).convert_alpha()
        # Start animation timer.
        self.animation_timer = 0

    # Function to update the animation counter.
    def update_anim(self) -> None:
        self.animation_timer -= dt

    def clamp(self) -> None:
        self.rect.clamp_ip(screen_rect)

    def move(self, y: int) -> None:
        self.rect.move_ip(0, y)
    
    def hit_ball(self, ball: Ball) -> None:
        if self.rect.colliderect(ball.rect):
            ball.vx = -ball.vx
            # Start animation timer.
            self.animation_timer = 100
    
    def draw(self) -> None:
        if self.animation_timer > 0:
            screen.blit(self.sprite_1, self.rect)
        else:
            screen.blit(self.sprite_0, self.rect)

# Create rackets.
left_pad = Paddle(50, "paddle_1.png", "paddle_2.png")
right_pad = Paddle(750, "paddle_3.png", "paddle_4.png")

# Create ball.
ball = Ball()

# Load background.
court = pygame.image.load("TennisCourt.png").convert()

# Main game loop. Runs 60 times per second.
while running:
    # Poll for events. Iterate through every event in the queue.
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the screen with color to clear previous frame.
    screen.fill("black")

    # -------------- UPDATE THE GAME HERE -----------------

    # Tick down timers.
    left_pad.update_anim()
    right_pad.update_anim()

    # Get state of keys.
    keys = pygame.key.get_pressed()

    # Move left racket.
    if keys[pygame.K_w]:
        left_pad.move(-10)
    if keys[pygame.K_s]:
        left_pad.move(10)

    # Move right racket.
    if keys[pygame.K_UP]:
        right_pad.move(-10)
    if keys[pygame.K_DOWN]:
        right_pad.move(10)

    # Clamp rackets.
    left_pad.clamp()
    right_pad.clamp()

    # Move ball each frame.
    ball.move()

    # Execute ball and racket collisions.
    ball.bounce()
    left_pad.hit_ball(ball)
    right_pad.hit_ball(ball)
    ball.respawn()

    # Draw court.
    screen.blit(court, screen_rect)

    # Draw rackets and ball.
    left_pad.draw()
    right_pad.draw()
    ball.draw()
    # -----------------------------------------------------
    
    # Flip display to render the new frame.
    pygame.display.flip()

    # Limit framerate to 60 FPS.
    dt = clock.tick(60)

pygame.quit()