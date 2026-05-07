import pygame
import random

window_x = 1080
window_y = 720
invader_amount = 8

#define colors
black = (0, 0, 0)
white = (255, 255, 255)
grey = (127, 127, 127)

#create stuff
pygame.init()
pygame.display.set_icon(pygame.image.load('alien.png'))
pygame.display.set_caption('SPACE INVADERS')
game_window = pygame.display.set_mode((window_x, window_y))
font = pygame.font.SysFont('Bahnschrift', 24)
smalltext = pygame.font.SysFont('Bahnschrift', 16)

#load materials
invader = pygame.image.load("alien.png")
gamer = pygame.image.load("player.png")
bulletimg = pygame.image.load("bullet.png")

def game(highscore):
    #on creation:
    #- create player
    #- create adversaries
    #- initialise score

    invader_list = []
    bullet = ["x", "y"]
    active_bullets = []
    player = ["x", "y"]
    player[0] = window_x / 2
    player[1] = window_y - 50
    score = 0

    #main actions
    #- handle adversarial movement
    #- handle player inputs (movement, shooting)
    #- handle shooting (collision, spawning new enemies, score)
    #- handle death
    while (1):
        game_window.fill(black)
        if score > highscore:
            highscore = score

        #player inputs
        for event in pygame.event.get():
            #close game
            if event.type == pygame.QUIT:  
                pygame.quit()
                quit()
            #mouse1 or spacebar for shooting bullet
            elif event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                bullet[0] = player[0] + 23
                bullet[1] = player[1]
                active_bullets.append(bullet)
            #moveleft or moveright
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT or event.key == pygame.K_a:
                    if player[0] > 50:
                        player[0] -= 15
                    else:
                        player[0] = 50
                if event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                    if player[0] < window_x - 50:
                        player[0] += 15
                    else:
                        player[0] = window_x - 50

        #keep number of enemies up
        while len(invader_list) < invader_amount:
            new_spawn = spawn_adversary()
            invader_list.append(new_spawn)

        #check all aliens
        for alien in invader_list:
            #check all bullets
            for shot in active_bullets:
                #does bullet position match alien position?
                #if y-xoords match, check if x-coords get within a certain range
                if -25 < (shot[1] - alien[1]) < 25:
                    if -5 < (shot[0] - alien[0]) < 25:
                        #explode
                        score += 1
                        invader_list.remove(alien)
                        active_bullets.remove(shot)
                        break
                #otherwise move bullet
                elif shot[1] > 0:
                    shot[1] -= .1
                #remove bullet if offscreen
                else:
                    active_bullets.remove(shot)

            #ALIENS GOT TOO CLOSE. U DIED
            if alien[1] >= window_y - 60:
                #play sound?
                game_over(highscore, score)

            #swap alien direction if near edge
            elif alien[0] < 50:
                alien[0] = 50
                alien[1] += 27
                alien[2] = "RIGHT"
            elif alien[0] > window_x - 50:
                alien[0] = window_x - 50
                alien[1] += 27
                alien[2] = "LEFT"
            #otherwise just move normally
            else:
                if alien[2] == "LEFT":
                    alien[0] -= .5
                if alien[2] == "RIGHT":
                    alien[0] += .5

            game_window.blit(invader, (alien[0], alien[1]))

        for shot in active_bullets:
            game_window.blit(bulletimg, (shot[0], shot[1]))
        game_window.blit(gamer, (player[0], player[1]))
        
        #debug
        # debug_text = font.render("newest spawn: " + str(new_spawn[0]) + " " + str(new_spawn[1]) + " " + new_spawn[2], True, white)
        # debug_surface = debug_text.get_rect()
        # debug_surface.midtop = (300, 100)
        # game_window.blit(debug_text, debug_surface)
        
        #display score
        score_text = font.render('Current Score: ' + str(score), True, white)
        score_text2 = score_text.get_rect()
        score_text2.midtop = (window_x / 4, 10)
        game_window.blit(score_text, score_text2)

        #display best score
        highscore_text = font.render('High Score: ' + str(highscore), True, white)
        highscore_text2 = highscore_text.get_rect()
        highscore_text2.midtop = (3 * window_x / 4, 10)
        game_window.blit(highscore_text, highscore_text2)
        pygame.display.flip()

#helper function for spawning an alien enemy
def spawn_adversary():
    new_alien = ["x", "y", "direction"]
    #generate a random x and y coordinate
    new_alien[0] = random.randint(50, window_x - 50)
    new_alien[1] = random.randint(25, 100)

    #randomly generate a starting direction
    directionalint = random.randint(0, 1)
    if directionalint == 0:
        new_alien[2] = "LEFT"
    else:
        new_alien[2] = "RIGHT"
    return new_alien

#handle game ending
def game_over(highscore, score):
    while(1):
        for event in pygame.event.get():
            #exit game if exit button to close window is pressed
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            #look for the requested keypresses (q,r)
            if event.type == pygame.KEYDOWN:
                #death
                if event.key == pygame.K_q:
                    pygame.quit()
                    quit()
                #run it again
                if event.key == pygame.K_r:
                    game(highscore)

        #display best score
        highscore_text = font.render('High Score: ' + str(highscore), True, white)
        highscore_text2 = highscore_text.get_rect()
        highscore_text2.midtop = (3 * window_x / 4, 10)
        game_window.blit(highscore_text, highscore_text2)

        #display score
        score_text = font.render('You scored: ' + str(score), True, white)
        score_text2 = score_text.get_rect()
        score_text2.midtop = (window_x / 4, 10)
        game_window.blit(score_text, score_text2)

        #display ending text
        gg_text = font.render('YOU DIED!', True, white)
        gg_text2 = gg_text.get_rect()
        gg_text2.midtop = (window_x / 2, window_y / 2)
        game_window.blit(gg_text, gg_text2)

        #inform player on choices
        game_over_smalltext = smalltext.render('Press q to quit or r to restart.', True, white)
        game_over_small = game_over_smalltext.get_rect()
        game_over_small.midtop = (window_x / 2, window_y / 2 + 30)
        game_window.blit(game_over_smalltext, game_over_small)

        pygame.display.flip()

game(15)