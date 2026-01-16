'''
-----------------------------------------------------------------------------
Program Name: (never put your personal name or information on the Internet)
Program Description:

-----------------------------------------------------------------------------
References:

(put a link to your reference here but also add a comment in the code below where you used the reference)

-----------------------------------------------------------------------------

Additional Libraries/Extensions:

(put a list of required extensions so that the user knows that they need to download extra features)

-----------------------------------------------------------------------------

Known bugs:

(put a list of known bugs here, if you have any)

----------------------------------------------------------------------------


Program Reflection:
I think this project deserves a level XXXXXX because ...

 Level 3 Requirements Met:
• 
•  
•  
•  
•  
• 

Features Added Beyond Level 3 Requirements:
• 
•  
•  
•  
•  
• 
-----------------------------------------------------------------------------
'''
#bru i forget all the normal functions over snow day i slept too much
import pygame


pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode((1000, 667))
pygame.display.set_caption("Game")

clock = pygame.time.Clock()
FPS = 60
running = True

# ------------------ LOAD IMAGES ------------------
# Frogman idle animation
images_frogman = []
for i in range(1, 12):
    images_frogman.append(pygame.image.load("idle" + str(i) + ".png").convert_alpha())

# Saw animation
images_saw = []
for i in range(1, 9):
    images_saw.append(pygame.image.load("saw" + str(i) + ".png").convert_alpha())

image_jump=('jump.png')
# ------------------ LOAD FONT ------------------
gamefont = pygame.font.Font("minecraft.ttf", 32)

# ------------------ LOAD SOUNDS ------------------
jump_sound = pygame.mixer.Sound("jump.wav")
saw_sound = pygame.mixer.Sound("buzz.wav")
death_sound = pygame.mixer.Sound("death.wav")

# adjust volume
jump_sound.set_volume(0.5)
saw_sound.set_volume(0.5)
death_sound.set_volume(0.5)

# ------------------ ANIMATION INDICES ------------------
frog_index = 0
saw_index = 0

# ------------------ GAME LOOP ------------------
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Play sounds on key press
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                jump_sound.play()
                screen.blit('jump.png',(400,200))
            if event.key == pygame.K_s: #i mean its either this or the buzzing sound goes on forever
                saw_sound.play()
            if event.key == pygame.K_d: #i cant die yet
                death_sound.play()

    screen.fill((255, 255, 255))

    # Animate frog
    frog_index += 0.1  # slower animation
    if frog_index >= len(images_frogman):
        frog_index = 0

    # Animate saw
    saw_index += 0.2  # faster animation
    if saw_index >= len(images_saw):
        saw_index = 0

    # Draw animations
    screen.blit(images_frogman[int(frog_index)], (400, 300))
    screen.blit(images_saw[int(saw_index)], (600, 300))

    pygame.display.update()

pygame.quit()
