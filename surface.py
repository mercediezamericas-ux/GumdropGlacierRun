#importing stuff
import pygame
from gumdrop import Gumdrop
from baddrop import Baddrop 
from runner import Infiniteground
from score import Score
from sky import Infinitesky
import math
import random
from coin import Coin
# from level import Boss
#game screen stuff
##need this for fonts


#reference i used for help for music  
#https://www.youtube.com/watch?v=2BikxsbkuIU
pygame.init()
pygame.font.init()


TS = 16
scale = 4
scale2 = 3
WIDTH = 10*TS*scale
HEIGHT = 10*TS*scale 
screen = pygame.display.set_mode((WIDTH,HEIGHT))
clock = pygame.time.Clock()

#tile_sheet = pygame.image.load('tilemap.png')
# need baddrop to start further back 
gumdrop = Gumdrop(200,350)
baddrop = Baddrop(100,435)
coin = Coin(WIDTH, HEIGHT) 
skystuff = Infinitesky(WIDTH, 7*TS*scale)
runner = Infiniteground (WIDTH, 7*TS*scale)
score = Score()

# boss = Boss(baddrop, WIDTH, HEIGHT)
#laoding in bonk here
#bruh now my bonk doesnt work
pygame.mixer.init()
bonk = pygame.mixer.Sound('bonk.mp3')
bonk_played = False
#defining stuff
coin_timer = 0
coin_delay = 2000 # js 2 seconds
coin_waiting = 0
final_round = False

font = pygame.font.Font("oj.ttf",size=100)
#pitting it on the surface
game_over_surface = font.render("Game Over", 1, (255,255,255))
game_over_rect = game_over_surface.get_rect()
game_over_rect.center = (WIDTH/2 , HEIGHT/2 - 5) #- GOES U

def make_bg(preview_png):
    bg=pygame.Surface((WIDTH, HEIGHT))
    bg.fill((137,207,240))  
#this is my defining stuff
    basesnow = preview.subsurface(( 0 * 17, 0 * 17, TS, TS))
    basesnow = pygame.transform.scale(basesnow, (TS *scale , TS *scale))
    tree = preview.subsurface(( 6 * 17, 2 * 17, TS, TS))
    tree = pygame.transform.scale(tree, (TS *scale , TS *scale))
    bigtree1 =  preview.subsurface(( 6 * 17, 1 * 17, TS, TS))
    bigtree1 =pygame.transform.scale(bigtree1, (TS *scale , TS *scale))
    bigtree2 =  preview.subsurface(( 6 * 17, 0 * 17, TS, TS))
    bigtree2 = pygame.transform.scale(bigtree2, (TS *scale , TS *scale))
    #this is all the pole parts
    polepart1 = preview.subsurface(( 6 * 17, 5 * 17, TS, TS))
    polepart1 = pygame.transform.scale(polepart1, (TS *scale , TS *scale))
    polepart2 =preview.subsurface(( 6 * 17, 4 * 17, TS, TS))
    polepart2 = pygame.transform.scale(polepart2, (TS *scale , TS *scale))
    polepart3 = preview.subsurface(( 6 * 17, 3 * 17, TS, TS))
    polepart3 = pygame.transform.scale(polepart3, (TS *scale , TS *scale))
    polepart4 = preview.subsurface((10* 17, 3*17 , TS,TS))
    polepart4 = pygame.transform.scale(polepart4, (TS *scale , TS *scale))
    polepart5 = preview.subsurface((9* 17, 3*17 , TS,TS))
    polepart5 = pygame.transform.scale(polepart5, (TS *scale , TS *scale))
    polepart6 = preview.subsurface((9* 17, 4*17 , TS,TS))
    polepart6 = pygame.transform.scale(polepart6, (TS *scale , TS *scale))
    #bliting
    for x in range(0,10):
        for y in range (7,10):
            bg.blit(basesnow, (x * TS * scale, y* TS * scale))
    for x in range(4,5):
        bg.blit(tree, (x * TS * scale, 7* TS * scale))
    for x in range(3,4):
        bg.blit(polepart1, (x*TS*scale, 5*TS*scale))
    for x in range(3,4):
        for y in range(5,7):
            bg.blit(polepart2, (x*TS*scale, y*TS*scale))
    for x in range(3,4):
        bg.blit(polepart3, (x*TS*scale, 4*TS*scale))
    for x in range (0,3):
        bg.blit(polepart4, (x* TS*scale, 4*TS*scale))
    for x in range(4,5):
        bg.blit(polepart4, (x* TS*scale, 4*TS*scale))
    for x in range(6,7):
        bg.blit(polepart4, (x* TS*scale, 4*TS*scale))
    for x in range(5,6):
        bg.blit(polepart5, (x* TS*scale, 4*TS*scale))
    for x in range(5,6):
        bg.blit(polepart6, (x*TS*scale, 5*TS*scale))
    for x in range(7,8):
        bg.blit(polepart5, (x* TS*scale, 4*TS*scale))
    for x in range(7,8):
        bg.blit(polepart6, (x*TS*scale, 5*TS*scale))
    for x in range(8,10):
        bg.blit(polepart4, (x* TS*scale, 4*TS*scale))
    for x in range (1,2):
        bg.blit(bigtree1, (x*TS*scale, 7*TS*scale))
    for x in range(1,2):
        bg.blit(bigtree2, (x*TS*scale, 6*TS*scale))        
    return bg

#################this is all the candy stuff###############
def make_bg2(preview2_png):
    bg2=pygame.Surface((WIDTH, HEIGHT))
    #defining
    candytree1 = preview2.subsurface(( 9 * 17, 2 * 19, TS, TS))
    candytree1 = pygame.transform.scale(candytree1, (TS *scale , TS *scale))
    
    ##blitting
    for x in range (2,3):
        bg2.blit(candytree1, (x*TS*scale, 8*TS*scale))
    return bg2
##okay now adding fonts 
    
#####################___game loop_____##################
    
preview = pygame.image.load('tilemap.png')
bg = make_bg("tilemap.png")
preview2 = pygame.image.load('candy.png')
bg2 = make_bg2 ('candy.png')

#################Fonts and text ####################
font = pygame.font.Font('OFL.ttf', size=75)
#putting it on the surface
title_surface = font.render("Gum Drop Glacier Run", 1, (255,255,255))
#make it a rect
title_rect = title_surface.get_rect()
title_rect.center = (WIDTH/2  , HEIGHT/2 - 150) #- GOES UP

font = pygame.font.Font ('OFL.ttf', size=40)
#putting it on the surface
gametitle_surface = font.render('Press "G" to Play!', 1, (255,209,220))
#make it a rect
title_rect2 = gametitle_surface.get_rect()
title_rect2.center = (WIDTH/2  , HEIGHT/2 +275) #- GOES UP

######final boss function #######
def final_boss(screen):
    screen.fill ((30,30,70))
    title = font.render ('final round!!', 1, (255,255,255))
    screen.blit(title, (200,100))
    fight = font.render ('Press SPACEBAR to fight!',1, (255,255,255))
    screen. blit(fight, (150, 450))

##################################################################################
################################################################################
#this where stuff gets real


# quit_flag = 0 
# while not quit_flag:
# i cant make this work kkkk
running = 1
quit_flag = 0
while running:
    
    screen.blit(bg,(0,0))
    screen.blit(title_surface,title_rect)
    screen.blit(gametitle_surface,title_rect2)
    
    events = pygame.event.get ()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            quit_flag = 1
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_g:
                running = 0
                print('p')
            
    clock.tick(160)
    pygame.display.flip()
    
    
######################instruction screen#####################
def instructions(screen):
    screen.fill ((180,220,245))
    title = font.render ('How to Play:' , 1 , (0,0,0))
    screen.blit(title, (150,50))
    controls = font.render('space - jump' , 1 , (0,0,0))
    screen.blit(controls, (100, 90))
    goal = font.render('  The goal is to collect all 3 coins \n that way you can defeat \n the final boss, aka the bad drop \n that has been \n following you the entire game.' , 1 , (0,0,0))
    screen.blit(goal, (25,120))
    move = font.render('Use the arrow keys to move back \n and forth!', 1, (0,0,0))
    screen.blit(move, (50,330))
    donits = font.render('you can jump on the donuts aviod the \n lolipops, but they act as walls', 1, (0,0,0), )
    screen.blit(donits, (50,400))
    hint = font.render ('HINT: you can double jump', 1, (0,0,0))
    screen.blit(hint, (100,490))
    start = font.render ('Press SPACE to start!' , 1, (0,0,0))
    screen.blit(start, (189,550))
    return
###make it play after instruction screen space to continue 
show_instructions = True

while show_instructions and not quit_flag:
#INSTRUCTIONS HERE
    for e in pygame.event.get():

        if e.type == pygame.QUIT:
            quit_flag = 1
            show_instructions = False
            running = 0

        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_SPACE:
                show_instructions = False

    if show_instructions:
         instructions(screen)

    pygame.display.flip()
    clock.tick(60)
running = 1 



##i need to get rid of some of the screen before  i continue so im gonna add a clock behind every thing 
pink = (246, 148, 193)
bg.fill (pink)
#gumdrop = Gumdrop(200,350)
sky = pygame.image.load("background.png").convert_alpha()
sky.set_alpha(128)
sky =pygame.transform.scale_by(sky, 0.40)
sky_WIDTH = sky.get_width()
sky_rect = sky.get_rect() 


#define game variables
scroll = 0 
tiles = math.ceil(WIDTH / sky_WIDTH) + 1 
print('tiles')
snow = preview.subsurface((5*17, 0*17 , TS, TS))
snow = pygame.transform.scale(snow, (TS*scale, TS*scale))


#####################this loop will be after the space down############

game_over = False
running= 1

while running and not quit_flag:
    #yay this works
    
    screen.fill((0,0,0))
    #I cant really figure out how to keep doing the same background without having to blit the entire screen again so i think right now a different color will surfice and we will just call it night time .... 
    dt = clock.tick(60)
    runner.update(dt)
    #def keys then pass it in 
    keys = pygame.key.get_pressed() 
    gumdrop.move(keys, skystuff.obstacles)
    gumdrop.update(7 * TS * scale, skystuff.obstacles)
    baddrop.update(gumdrop)
    if gumdrop.rect.colliderect(baddrop.rect):
        game_over = True
        running = 0
    
## ok so if gumdrop collects a coin then it adds one point
# if gumdrop hits the obstacle then game over
    #for donut in skystuff.obstacles:
        #if gumdrop.rect.colliderect(donut):
            #if not bonk_played:
                #bonk.play()
                #bonk_played = True
                #break from this loop 
            #break
       # else:
           # bonk_played = False
            
            
            ## check all the donuts first instead
    touching_donut = False

    for donut in skystuff.obstacles:
        if gumdrop.rect.colliderect(donut):
            touching_donut = True

        if touching_donut:
            if not bonk_played:
                bonk.play()
                bonk_played = True
        else:
             bonk_played = False

            ###yayyyy bonk works
            #bonk no work anymore 
#IF BADDROP cataches you then game over 
    if gumdrop.rect.colliderect(coin.rect) and not coin_waiting:
        score.add_point()
        skystuff.speed += 1
        coin_waiting = 1
        coin_timer = 0
#         coin.spawn()
        #adding the collect speed for each coin
        runner.speed += 1
        if score.score >= 3:
            final_round = True
            running = 0
            
    for obstacle in runner.obstacles:
        if gumdrop.rect.colliderect(obstacle):
            print('game over')
            game_over = True
            running = 0
            break 
      #if bad drop catches up then end game
    
    # now make coin wait bc i dont like that its going so fast 
    if coin_waiting:
        coin_timer += dt
    
        if coin_timer >=coin_delay:
            coin.spawn()
            coin_waiting = 0 
        
        
    #drawing scrolling sky thing
    for i in range(tiles):
        screen.blit(sky, (i * sky_WIDTH + scroll, 0))
    for x in range(0,10):
        for y in range (7,10):
            screen.blit(snow, (x*TS*scale, y*TS*scale))
    #def scroll
    scroll -= 2
    #this works by negative values pushing the sky to the left and positive values moving sky to the right 

    if scroll > sky_WIDTH:
        #change this from zero to sky width 
        scroll = sky_WIDTH



#this is all my draw stuff 
    runner.draw(screen)
    gumdrop.draw(screen)
    score.draw(screen)
    baddrop.draw (screen)
    if not coin_waiting:
        coin.draw(screen)
    skystuff.update(dt)
    skystuff.draw(screen)
#events and stuff 
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            quit_flag = 1
        if e.type == pygame.KEYDOWN:

            if e.key == pygame.K_SPACE:
                gumdrop.jump()
                
    pygame.display.flip()
    
#########final boss intro screen #######################

gumdrop_health = 5
baddrop_health = 5

gumdrop_shots = []
baddrop_shots = []

shot_speed = 7
# so that the bad dropp shoots automatically

baddrop_shoot_timer = 0
baddrop_shoot_delay = 1

if final_round and not quit_flag:
    gumdrop.rect.x = 100
    baddrop.rect.x = 450

    gumdrop.rect.y = 350
    baddrop.rect.y = 350

    boss_running = True
    boss_shot_timer = 0

    while boss_running and not quit_flag:

        dt = clock.tick(60) / 1000
        if baddrop_shoot_timer >= baddrop_shoot_delay:
            bullet = pygame.Rect(baddrop.rect.left, baddrop.rect.centery, 20, 20)  
            baddrop_shoot_timer = 0

        screen.fill((30, 30, 70))

        final_boss(screen)
        gumdrop.draw(screen)
        baddrop.draw(screen)

######### from video ; gumdrop shots
        for shot in gumdrop_shots[:]:
            shot.x += shot_speed
            pygame.draw.circle(screen, (255, 105, 180), shot.center, 10)

            if shot.colliderect(baddrop.rect):
                baddrop_health -= 1
                gumdrop_shots.remove(shot)
            elif shot.left > WIDTH:
                gumdrop_shots.remove(shot)

######from video; baddrop shots
                ## i want them to be automatic 
        for shot in baddrop_shots[:]:
            shot.x -= shot_speed
            pygame.draw.circle(screen, (255, 105, 180), shot.center, 10)

            if shot.colliderect(gumdrop.rect):
                gumdrop_health -= 1
                baddrop_shots.remove(shot)
            elif shot.right < 0:
                baddrop_shots.remove(shot)

###############Health font and bliting #############
        health_font = pygame.font.Font('OFL.ttf', 25)
        screen.blit(health_font.render(f"Gumdrop: {gumdrop_health :}", 1, (255, 255, 255)), (30, 30))
        screen.blit(health_font.render(f"Baddrop: {baddrop_health}", 1, (255, 255, 255)), (WIDTH-200, 30))
#################
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                quit_flag = 1
                boss_running = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE:
                    shot = pygame.Rect(gumdrop.rect.right, gumdrop.rect.centery, 20, 20)
                    gumdrop_shots.append(shot)
        if gumdrop_health <= 0 or baddrop_health <= 0:
            boss_running = False

        pygame.display.flip()
    
###########################game over screen ######################
play_again_font = pygame.font.Font ('OFL.ttf', size = 40)
play_again_surf = play_again_font.render ('Press R to exit', 1, (255,255,255))
play_again_rect = play_again_surf.get_rect()
play_again_rect.center = (WIDTH/2, HEIGHT/2+100) 
red = (255, 0, 0)
bg.fill(red)

restart = 0
running = 1
#need to prevent game screen from just appearing
while running and not quit_flag and game_over :
    screen.blit(bg,(0,0))
    screen.blit(game_over_surface, game_over_rect)
    screen.blit(play_again_surf, play_again_rect)

    pygame.display.flip()
    clock.tick(60)
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            running = 0
            quit_flag = 1
        if e.type == pygame.KEYDOWN:
            if e.key == pygame.K_r:
                running = 0
                
             

    pygame.display.flip()

    #vicente helped me realize that if i wanted to start the game again i would have to reset all the settings
    #however i ultiamtely chose not to use it but he did help! 
    if not quit_flag:
        gumdrop = Gumdrop(200,350)
        baddrop = Baddrop(100,435)
        coin = Coin(WIDTH, HEIGHT)
        skystuff = Infinitesky(WIDTH, 7*TS*scale)
        runner = Infiniteground(WIDTH, 7*TS*scale)
        score = Score()
#we need to reset all the variables adn restart the game 
        bonk_played = False
        coin_waiting = 0
        coin_timer = 0 
        scroll = 0

    pygame.display.flip()

pygame.mixer.quit()
pygame.quit()