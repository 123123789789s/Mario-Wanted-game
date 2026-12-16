import pygame 
import asyncio 
import random

game_width = 800
game_hight = 600

class Block(pygame.Rect):
    def __init__(self, coordinates, size, character):
        pygame.Rect.__init__(self, coordinates, size)
        self.name = character[0]
        self.image = character[1]

mario_image = pygame.transform.scale(pygame.image.load("mario.png"), (80,90))
luigi_image = pygame.transform.scale(pygame.image.load("luigi.png"), (80,90))
yoshi_image = pygame.transform.scale(pygame.image.load("yoshi.png"), (80,90))
wario_image = pygame.transform.scale(pygame.image.load("wario.png"), (90,100))
character_types = [
    ("mario", mario_image),
    ("luigi", luigi_image),
    ("yoshi", yoshi_image),
    ("wario", wario_image)
]

pygame.init()
window = pygame.display.set_mode((game_width, game_hight))
pygame.display.set_caption("Mario Wanted!")
clock = pygame.time.Clock()
game_font = pygame.font.Font("mario-font.ttf", 20)
game_over_font = pygame.font.Font("mario-font.ttf", 100)

characters = []
count = 10 
wanted_name = ""
game_over = False
score = 0 

def get_xy():
    x = random.randint(0, game_width-90)
    y = random.randint(0, game_hight-100)
    return (x,y)

def generate_game():
    global wanted_name
    characters.clear()
    random.shuffle(character_types)
    wanted_character = random.choice(character_types)
    wanted_name, wanted_image = wanted_character
    characters.append(Block(get_xy(), wanted_image.get_size(), wanted_character))

    while len(characters) != count: 
        random_character = random.choice(character_types)
        random_name, random_image = random_character
        if random_name != wanted_name:
            characters.append(Block(get_xy(), random_image.get_size(), random_character))


def draw():
    window.fill("black")
    if game_over:
        text_surface = game_over_font.render("Game Over: " + str(score), False, "white")
        window.blit(text_surface, (80,200))
    else:
        for character in characters:
            window.blit(character.image, character)
        text_surface = game_font.render("wanted: " + wanted_name + " |Score: " + str(score),  False, "white")
        window.blit(text_surface, (10,10))

async def main():
    global score, count, game_over
    generate_game()

    while True: 
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                pygame.quit()
                return()

            if event.type == pygame.MOUSEBUTTONUP:
                if game_over:
                    score = 0 
                    count = 10
                    game_over = False
                    generate_game()
                else:
                    for character in reversed(characters):
                        if character.collidepoint(event.pos):
                            if character.name == wanted_name:
                                score += 1
                                count += 1 
                                generate_game()
                            else:
                                game_over = True
                            break

        draw()
        pygame.display.update()
        clock.tick(10)
        await asyncio.sleep(0)
asyncio.run(main())