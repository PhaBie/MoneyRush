import math
import os
import sys
import random
from pathlib import Path

# Capture BASE_DIR before `import pgzrun` overwrites `__file__` via builtins.__dict__.
if getattr(sys, "frozen", False):
    BASE_DIR = Path(getattr(sys, "_MEIPASS", Path(sys.executable).resolve().parent))
elif getattr(sys, "_pgzrun", False):
    from pgzero import loaders
    BASE_DIR = Path(loaders.root).resolve()
else:
    BASE_DIR = Path(__file__).resolve().parent
os.chdir(BASE_DIR)

import pgzrun
import pygame
from pgzero import loaders
from pgzero.actor import Actor
from pygame import Rect

loaders.set_root(str(BASE_DIR))

WIDTH = 960
HEIGHT = 640
TITLE = "MONEY RUSH - The Rich Collector"
ICON = str(BASE_DIR / "images" / "coin.png")

GOLD = (255, 196, 55)
PALE_GOLD = (255, 225, 145)
DARK = (13, 14, 25)
PANEL = (25, 26, 42)
WHITE = (245, 244, 238)
MUTED = (165, 166, 183)

# Game states: menu -> playing -> gameover
game_state = "menu"
score = 0
lives = 3
best_score = 0
elapsed = 0.0
spawn_timer = 0.0
coins = []
particles = []
# Fixed decorative stars; keep random gameplay values independent of drawing.
STARS = [(random.randint(0, WIDTH), random.randint(0, HEIGHT)) for _ in range(55)]
def scale_actor(actor, factor):
    w, h = actor._orig_surf.get_size()
    scaled = pygame.transform.smoothscale(
        actor._orig_surf,
        (max(1, int(w * factor)), max(1, int(h * factor))),
    )
    actor._orig_surf = actor._surf = scaled
    actor._update_pos()


player = Actor("moneybot")
scale_actor(player, 0.19)
player.pos = (WIDTH // 2, HEIGHT - 112)

def new_coin():
    coin = Actor("coin")
    scale_actor(coin, random.uniform(0.48, 0.66))
    coin.x = random.randint(55, WIDTH - 55)
    coin.y = random.randint(-150, -45)
    # Store the falling speed separately from the Actor.
    return [coin, random.uniform(175, 255) + min(score * 4, 150)]

def start_game():
    global game_state, score, lives, elapsed, spawn_timer, coins, particles
    score = 0
    lives = 3
    elapsed = 0.0
    spawn_timer = 0.0
    coins = [new_coin() for _ in range(4)]
    particles = []
    player.pos = (WIDTH // 2, HEIGHT - 112)
    game_state = "playing"

def add_burst(x, y):
    for _ in range(10):
        angle = random.random() * 6.283
        speed = random.uniform(65, 190)
        particles.append([x, y, math.cos(angle) * speed, math.sin(angle) * speed, 0.55])

def update(dt):
    global score, lives, elapsed, spawn_timer, game_state, best_score, coins, particles
    if game_state != "playing":
        return

    elapsed += dt
    # Player movement: arrow keys or A/D.
    move = 0
    if keyboard.left or keyboard.a:
        move -= 1
    if keyboard.right or keyboard.d:
        move += 1
    player.x += move * 430 * dt
    player.x = max(62, min(WIDTH - 62, player.x))

    # Coins fall faster as the score increases.
    spawn_timer += dt
    target_count = min(5 + score // 8, 10)
    if spawn_timer >= max(0.34, 0.95 - score * 0.012) and len(coins) < target_count:
        coins.append(new_coin())
        spawn_timer = 0

    for item in coins[:]:
        coin, speed = item
        coin.y += speed * dt
        if player.colliderect(coin):
            score += 1
            add_burst(coin.x, coin.y)
            coins.remove(item)
            try:
                sounds.getcoin.play()
            except Exception:
                pass
        elif coin.y > HEIGHT + 45:
            coins.remove(item)
            lives -= 1
            try:
                sounds.misscoin.play()
            except Exception:
                pass
            if lives <= 0:
                game_state = "gameover"
                best_score = max(best_score, score)
                try:
                    sounds.gameover.play()
                except Exception:
                    pass
                break

    for p in particles[:]:
        p[0] += p[2] * dt
        p[1] += p[3] * dt
        p[4] -= dt
        if p[4] <= 0:
            particles.remove(p)

def draw_background():
    screen.fill(DARK)
    # Subtle vertical gold-lit bands and stars.
    for i in range(0, HEIGHT, 4):
        shade = 14 + int(7 * (i / HEIGHT))
        screen.draw.line((0, i), (WIDTH, i), (shade, shade, shade + 9))
    for x, y in STARS:
        screen.draw.filled_circle((x, y), 1, (72, 66, 48))
    # Floor line.
    screen.draw.line((0, HEIGHT - 38), (WIDTH, HEIGHT - 38), (116, 80, 28))
    screen.draw.filled_rect(Rect((0, HEIGHT - 36), (WIDTH, 36)), (22, 20, 25))

def draw_heart(x, y, size=10, color=(255, 105, 112)):
    r = size // 2
    pygame.draw.circle(screen.surface, color, (x - r, y - 2), r)
    pygame.draw.circle(screen.surface, color, (x + r, y - 2), r)
    pygame.draw.polygon(
        screen.surface,
        color,
        [(x - size, y), (x + size, y), (x, y + size + 2)],
    )

def draw_hud():
    screen.draw.filled_rect(Rect((18, 16), (WIDTH - 36, 64)), (24, 24, 39))
    screen.draw.rect(Rect((18, 16), (WIDTH - 36, 64)), (126, 91, 38))
    screen.draw.text(f"SCORE  {score}", (42, 32), fontsize=34, color=GOLD, bold=True)
    screen.draw.text("LIVES", (WIDTH - 250, 35), fontsize=26, color=(255, 105, 112), bold=True)
    for i in range(lives):
        draw_heart(WIDTH - 150 + i * 28, 46)
    screen.draw.text(f"BEST  {best_score}", (WIDTH // 2 - 62, 39), fontsize=20, color=PALE_GOLD)

def draw():
    draw_background()

    if game_state == "menu":
        screen.draw.text("MONEY RUSH", center=(WIDTH//2, 150), fontsize=82, color=GOLD, bold=True)
        screen.draw.text("THE RICH COLLECTOR", center=(WIDTH//2, 214), fontsize=30, color=WHITE)
        player.pos = (WIDTH//2, 405)
        player.draw()
        screen.draw.text("COLLECT THE GOLD. BUILD YOUR FORTUNE.", center=(WIDTH//2, 505), fontsize=24, color=PALE_GOLD)
        screen.draw.filled_rect(Rect((WIDTH//2-145, 545), (290, 58)), (161, 104, 20))
        screen.draw.rect(Rect((WIDTH//2-145, 545), (290, 58)), GOLD)
        screen.draw.text("PRESS SPACE TO PLAY", center=(WIDTH//2, 574), fontsize=23, color=WHITE, bold=True)
        screen.draw.text("MOVE:  LEFT / RIGHT  OR  A / D", center=(WIDTH//2, 620), fontsize=18, color=MUTED)
        return

    if game_state == "playing":
        draw_hud()
        for coin, speed in coins:
            coin.draw()
        player.draw()
        for x, y, vx, vy, life in particles:
            radius = max(1, int(4 * life / 0.55))
            screen.draw.filled_circle((int(x), int(y)), radius, GOLD)
        screen.draw.text("LEFT / RIGHT  OR  A / D  TO MOVE", midbottom=(WIDTH//2, HEIGHT-8), fontsize=17, color=MUTED)
        return

    # Game over screen.
    draw_hud()
    for coin, speed in coins:
        coin.draw()
    player.draw()
    screen.draw.filled_rect(Rect((WIDTH//2-255, 190), (510, 275)), (19, 19, 31))
    screen.draw.rect(Rect((WIDTH//2-255, 190), (510, 275)), GOLD)
    screen.draw.text("GAME OVER", center=(WIDTH//2, 250), fontsize=64, color=GOLD, bold=True)
    screen.draw.text(f"YOUR SCORE: {score}", center=(WIDTH//2, 325), fontsize=34, color=WHITE)
    screen.draw.text(f"BEST SCORE: {best_score}", center=(WIDTH//2, 370), fontsize=24, color=PALE_GOLD)
    screen.draw.text("PRESS SPACE TO PLAY AGAIN", center=(WIDTH//2, 425), fontsize=23, color=WHITE)

def on_key_down(key):
    global game_state
    if key == keys.SPACE or key == keys.RETURN:
        if game_state in ("menu", "gameover"):
            start_game()
    elif key == keys.ESCAPE and game_state == "playing":
        game_state = "menu"

pgzrun.go()
