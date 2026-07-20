import pygame
from pygame import *
from tkinter import *
from pickle import *
from time import time as timer
from config import *


#////////////////////////////////////////////////////////////
class Camera(object):
    def __init__(self, camera_func, width, height):
        self.camera_func = camera_func
        self.state = Rect(0, 0, width, height)
	
    def apply(self, target):
        return target.rect.move(self.state.topleft)

    def update(self, target):
        self.state = self.camera_func(self.state, target.rect)
    

class Platform(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((PLATFORM_WIDTH, PLATFORM_HEIGHT))
        self.image = image.load("platform.png")
        self.rect = Rect(x, y, PLATFORM_WIDTH, PLATFORM_HEIGHT)

class Door(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((30, 70))
        self.image = image.load("door.png")
        self.rect = Rect(x, y, 30, 70)

class Save(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((40, 80))
        self.image = image.load("lamp/lamp_1.png")
        self.rect = Rect(x, y, 40, 80)
        self.fire = False
        self.save = False
        self.i = 0
    def anim_loop(self, anim, i=0, c=12, speed=5):
        self.image = anim[i//speed%c]

        
class Hero_health(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((43, 41))
        self.image = image.load("hero/hero_health.png")
        self.rect = Rect(x, y, 43, 41)


#----------------START-MENU------------------
class Menu_bg(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((1360, 764))
        self.image = image.load("menu/menu.png")
        self.rect = Rect(x, y, 1360, 764)
class Menu_button_continue(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((265, 97))
        self.image = image.load("menu/menu_button_1.png")
        self.rect = Rect(x, y, 265, 97)
class Menu_button_newgame(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((271, 104))
        self.image = image.load("menu/menu_button_2.png")
        self.rect = Rect(x, y, 271, 104)
class Menu_button_exit(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.image = Surface((289, 101))
        self.image = image.load("menu/menu_button_3.png")
        self.rect = Rect(x, y, 289, 101)
#--------------------------------------------

#/////////////////ВРАГИ/////////////////
#===========Zomby===========
class Zomby(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.xvel = 0   
        self.startX = x
        self.startY = y
        self.image = Surface((ZWIDTH,ZHEIGHT))
        self.image = image.load("mobs/mob1.png")
        self.rect = Rect(x, y, ZWIDTH, ZHEIGHT)
        self.yvel = 0
        self.onGround = False
        self.heat = False
        self.health = 10
        self.dmg = 1
    def collide(self, xvel, yvel, platforms):
        for p in platforms:
            if sprite.collide_rect(self, p):

                if xvel > 0:                      
                    self.rect.right = p.rect.left 

                if xvel < 0:                      
                    self.rect.left = p.rect.right 

                if yvel > 0:                      
                    self.rect.bottom = p.rect.top
                    self.onGround = True          
                    self.yvel = 0               

                if yvel < 0:                   
                    self.rect.top = p.rect.bottom
                    self.yvel = 0 

    def update(self, zleft, zright, platforms, ZMOVE_SPEED):
        if zleft:
            self.xvel = -ZMOVE_SPEED
 
        if zright:
            self.xvel = ZMOVE_SPEED
         
        if not(zleft or zright):
            self.xvel = 0
        if not self.onGround:
            self.yvel +=  GRAVITY

        self.onGround = False; 
        self.rect.y += self.yvel
        self.collide(0, self.yvel, platforms)

        self.rect.x += self.xvel
        self.collide(self.xvel, 0, platforms)
    def anim_loop(self, anim, i=0, c=12, speed=5):
        self.image = anim[i//speed%c]
        
    def attk(self, enemy):
        enemy.health -= self.dmg

#===========Killer===========
class Killer(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.xvel = 0   
        self.startX = x
        self.startY = y
        self.image = Surface((ZWIDTH,ZHEIGHT))
        self.image = image.load("mobs/mob2.png")
        self.rect = Rect(x, y, WIDTH, HEIGHT)
        self.yvel = 0
        self.onGround = False
    def collide(self, xvel, yvel, platforms):
        for p in platforms:
            if sprite.collide_rect(self, p):

                if xvel > 0:                      
                    self.rect.right = p.rect.left 

                if xvel < 0:                      
                    self.rect.left = p.rect.right 

                if yvel > 0:                      
                    self.rect.bottom = p.rect.top
                    self.onGround = True          
                    self.yvel = 0               

                if yvel < 0:                   
                    self.rect.top = p.rect.bottom
                    self.yvel = 0 

    def update(self, zleft, zright, platforms, MOVE_SPEED):
        if zleft:
            self.xvel = -MOVE_SPEED
 
        if zright:
            self.xvel = MOVE_SPEED
         
        if not(zleft or zright):
            self.xvel = 0
        if not self.onGround:
            self.yvel +=  GRAVITY

        self.onGround = False; 
        self.rect.y += self.yvel
        self.collide(0, self.yvel, platforms)

        self.rect.x += self.xvel
        self.collide(self.xvel, 0, platforms)

#===========Screamer===========
class Screamer(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.xvel = 0   
        self.startX = x
        self.startY = y
        self.image = Surface((ZWIDTH,ZHEIGHT))
        self.image = image.load("mobs/mob3.png")
        self.rect = Rect(x, y, WIDTH, HEIGHT)
        self.yvel = 0
        self.onGround = False
    def collide(self, xvel, yvel, platforms):
        for p in platforms:
            if sprite.collide_rect(self, p):

                if xvel > 0:                      
                    self.rect.right = p.rect.left 

                if xvel < 0:                      
                    self.rect.left = p.rect.right 

                if yvel > 0:                      
                    self.rect.bottom = p.rect.top
                    self.onGround = True          
                    self.yvel = 0               

                if yvel < 0:                   
                    self.rect.top = p.rect.bottom
                    self.yvel = 0 

    def update(self, zleft, zright, platforms, MOVE_SPEED):
        if zleft:
            self.xvel = -MOVE_SPEED
 
        if zright:
            self.xvel = MOVE_SPEED
         
        if not(zleft or zright):
            self.xvel = 0
        if not self.onGround:
            self.yvel +=  GRAVITY

        self.onGround = False; 
        self.rect.y += self.yvel
        self.collide(0, self.yvel, platforms)
        
#///////////////////////////////////////////////////
        
#===========Hero===========    
class Player(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.xvel = 0   
        self.startX = x
        self.startY = y
        self.image = Surface((WIDTH,HEIGHT))
        self.image = image.load("hero/gamer.png")
        self.rect = Rect(x, y, WIDTH, HEIGHT)
        self.yvel = 0
        self.cur_anim = "STAY"
        self.onGround = False
        self.fall = True
        self.heat = False
        self.health = 6
        self.dmg = 2
        self.last_anim = False
    def is_collided_with(self, sprite):
        return self.rect.colliderect(sprite.rect)
    def collide(self, xvel, yvel, platforms):
        for p in platforms:
            if sprite.collide_rect(self, p):

                if xvel > 0:                      
                    self.rect.right = p.rect.left 

                if xvel < 0:                      
                    self.rect.left = p.rect.right 

                if yvel > 0:                      
                    self.rect.bottom = p.rect.top
                    self.onGround = True
                    self.fall = False
                    self.yvel = 0               

                if yvel < 0:                   
                    self.rect.top = p.rect.bottom
                    self.yvel = 0 

    def update(self, left, right, up, fight, platforms, i, MOVE_SPEED):
        if up:
            if self.onGround:
                self.yvel = -JUMP_POWER
                
        if left:
            self.xvel = -MOVE_SPEED
 
        if right:
            self.xvel = MOVE_SPEED
            
        if not(left or right):
            self.xvel = 0
        if not self.onGround:
            self.yvel +=  GRAVITY

        self.onGround = False
        self.rect.y += self.yvel
        self.collide(0, self.yvel, platforms)

        if not self.heat or self.fall:
            self.rect.x += self.xvel
        self.collide(self.xvel, 0, platforms)



    def anim_loop(self, anim, i=0, c=12, speed=5):
        self.image = anim[i//speed%c]

    def gameover_anim_loop(self, anim, i=0, c=12, speed=5):
        if self.last_anim:
            self.image = anim[12]
        else:
            if (i//speed%c) >= 12:
                self.last_anim = True
            self.image = anim[i//speed%c]


    def attk(self, enemy):
        enemy.health -= self.dmg



                
                
            
            
def save(hero):
    with open('data.pickle', 'wb') as f:
        dump(hero.rect, f)
def loading(hero):
    with open('data.pickle', 'rb') as f:
        hero.rect = load(f)
    

def camera_configure(camera, target_rect):
    l, t, _, _ = target_rect
    _, _, w, h = camera
    l, t = -l+WIN_WIDTH / 2, -t+WIN_HEIGHT / 2

    l = min(0, l)                           
    l = max(-(camera.width-WIN_WIDTH), l)   
    t = max(-(camera.height-WIN_HEIGHT), t) 
    t = min(0, t)                           

    return Rect(l, t, w, h)

game = False
click = False
def menu_game():
    global game, click

    pygame.init()
    screen = pygame.display.set_mode(DISPLAY, pygame.FULLSCREEN) 
    pygame.display.set_caption("cool game") 
    bg = Surface((WIN_WIDTH,WIN_HEIGHT))
    bg.fill(Color('#FFC0CB'))

    timer = pygame.time.Clock()

    menu_bg = Menu_bg(0,0)
    button_cont = Menu_button_continue(900, 200)
    button_ng = Menu_button_newgame(900, 300)
    button_exit = Menu_button_exit(900, 400)

    while 1:
        timer.tick(FPS)
        screen.blit(menu_bg.image, (0, 0))

        screen.blit(button_cont.image, (900, 200))
        screen.blit(button_ng.image, (900, 300))
        screen.blit(button_exit.image, (900, 400))

        pos = pygame.mouse.get_pos()
        mouse_x, mouse_y = pos

        for e in pygame.event.get():           
            if e.type == QUIT:
                exit()
            if e.type == MOUSEBUTTONDOWN:
                click = True
            if e.type == MOUSEBUTTONUP:
                click = False

        if button_cont.rect.x<=mouse_x<=button_cont.rect.x+250 and button_cont.rect.y<=mouse_y<=button_cont.rect.y+97 and click:
            game = True
            return

        elif button_ng.rect.x<=mouse_x<=button_ng.rect.x+250 and button_ng.rect.y<=mouse_y<=button_ng.rect.y+97 and click:
            game = True

        elif button_exit.rect.x<=mouse_x<=button_exit.rect.x+250 and button_exit.rect.y<=mouse_y<=button_exit.rect.y+97 and click:
            exit()
        
             
        
        pygame.display.update()

    
def main():
    global hero_anims, rhero_anims
    MOVE_SPEED = 6
    ZMOVE_SPEED = 2

    
    pygame.init()  
    screen = pygame.display.set_mode(DISPLAY, pygame.FULLSCREEN) 
    pygame.display.set_caption("cool game") 
    bg = Surface((WIN_WIDTH,WIN_HEIGHT))

    hero = Player(1560,120) 
    try:
        loading(hero)
    except:
        pass
    mob = Zomby(2441, 590)
    left = right = False
    left1 = right1 =  False
    zleft = True
    zright = False
    up = False
    fight = False
    stay_timer = 0
    stop_timer = 0
                                         
    bg.fill(Color(BACKGROUND_COLOR))

    entities = pygame.sprite.Group()
    platforms = []
    entities.add(hero)
    entities.add(mob)

    doors = []
    saves = []

    level_2 = [
       "-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-              ---                                               -----                                                                                                                                                                                                                                                                                                                                                                                -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                                               ---                                                                                                                                                                                                                                                                                                                                                                                                   -",
       "-                                                                   -----                                                                                                                                                                                                                                                                                                                                                                             -",
       "-                                                                          --                                                                                                                                                                                                                                                                                                                                                                         -",
       "-          -                           --                                                                                                                                                                                                                                                                                                                                                                                                             -",
       "-                                                                                                                                                                                                                                                                                                                                                                                                                                                     -",
       "-                /                                       --                        --                                                                                                                                                                                                                                                                                                                                                                 -",
       "-    !           -                                                                                        /                                                                                                                                                                                                                                                                                                                                    !      -",
       "-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------"]
    
    level_3 = [
       "--------------------------------------------------------------------------------------------------------",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "-                                                                                                      -",
       "- !                                                                                                    -",
       "--------------------------------------------------------------------------------------------------------"]

    timer = pygame.time.Clock()
    
    hero_y = [1000]

    level = level_2
    
    def lvl_generic(level, entities, platforms, doors):
        x=0
        y=0
        i=0
        for row in level:
            for col in row:
                if col == "-":
                    pf = Platform(x,y)
                    entities.add(pf)
                    platforms.append(pf)
                if col == "!":
                    door = Door(x,y)
                    entities.add(door)
                    doors.append(door)
                if col == "/":
                    save = Save(x-10,y-90)
                    entities.add(save)
                    saves.append(save)
                
                        
                x += PLATFORM_WIDTH 
            y += PLATFORM_HEIGHT    
            x = 0
            
    lvl_generic(level, entities, platforms, doors)
    
    total_level_width  = len(level[0])*PLATFORM_WIDTH 
    total_level_height = len(level)*PLATFORM_HEIGHT   
       
    camera = Camera(camera_configure, total_level_width, total_level_height)

    total_level_width  = len(level[0])*PLATFORM_WIDTH
    total_level_height = len(level)*PLATFORM_HEIGHT


#""""Здоровье"""""
    hero_healthes = []

    for i in range(0,6):
        heart = Hero_health(i*43, 41)
        hero_healthes.append(heart)

    collision = False
    c = 0
    old_mob_x = mob.rect.x
    stop = False
    stop_t = False
    chek_see = True
    gameover = False

    i = 0
    zi = 0
    i_not = 0
    stay = 0
    chek = False
    last_dir = "LEFT"
    while 1:
        i += 1
        zi += 1
        for s in saves:
            s.i += 1
        
        timer.tick(FPS)
        screen.blit(bg, (0,0))

        
        hero.update(left, right, up, fight,  platforms, i, MOVE_SPEED)
        mob.update(zleft, zright,  platforms, ZMOVE_SPEED)


        for s in saves:
            if s.rect.x-20<=hero.rect.x<=s.rect.x+20 and not s.fire and not s.save:
                s.save = True
                s.i = 0
            elif s.i > 80 and s.save and not s.fire:
                save(hero)
                s.i = 0
                s.save = False
                s.fire = True
            if s.save and not s.fire:
                s.anim_loop(ANIMATION_LAMP, s.i, 10, 8)
            elif s.fire:
                s.anim_loop(ANIMATION_LAMP_FIRE, s.i, 10, 8)            
        if not gameover: 
            if mob.rect.y-100<= hero.rect.y <= mob.rect.y+100 and mob.rect.x-250<= hero.rect.x <= mob.rect.x+250 and chek_see:
                i_can_see_you = True
                
            else:
                i_can_see_you = False
            if mob.rect.y-20<= hero.rect.y <= mob.rect.y+20 and mob.rect.x-80<= hero.rect.x <= mob.rect.x+80:
                zomby_attack = True
                stop_t = True
            else:
                zomby_attack = False

        if stop_t:
            stop_timer += 1


        #================Zomby================
        if not i_can_see_you:
            ZMOVE_SPEED = 2
            if old_mob_x == mob.rect.x:
                zright = not zright
                zleft = not zleft
            else:
                old_mob_x = mob.rect.x
        else:
            ZMOVE_SPEED = 10
            if hero.rect.x < mob.rect.x:
                zleft = True
                zright = False
            elif hero.rect.x > mob.rect.x:
                zright = True
                zleft = False


            
                
        if mob.heat and zi>=len(ANIMATION_MOB_LEFT_FIGHT)*4:
            mob.heat = False

        if zleft:
            mob.anim_loop(ANIMATION_MOB_LEFT_WALK, zi, 6, 10)
            if hero.health <= 0:
                    hero.gameover_anim_loop(ANIMATION_GAME_OVER, i, 14)
                    i_can_see_you = False
                    zomby_attack = False
                    gameover = True
            else:
                if i_can_see_you:
                    mob.image = ANIMATION_MOB_LEFT_FIGHT[0]
                if mob.heat:
                    #ZMOVE_SPEED = 0
                    mob.anim_loop(ANIMATION_MOB_LEFT_FIGHT, zi, 4, 8)
                    hero.anim_loop(hero_anims['RIGHT_HIT'], i, 3, 8)
        if zright:
            mob.anim_loop(ANIMATION_MOB_RIGHT_WALK, zi, 6, 10)
            if hero.health <= 0:
                    hero.gameover_anim_loop(ANIMATION_GAME_OVER, i, 14)
                    i_can_see_you = False
                    zomby_attack = False
                    gameover = True
            else:
                if i_can_see_you:
                    mob.image = ANIMATION_MOB_RIGHT_FIGHT[0]
                if mob.heat:
                    #ZMOVE_SPEED = 0
                    mob.anim_loop(ANIMATION_MOB_RIGHT_FIGHT, zi, 4, 8)
                    hero.anim_loop(hero_anims['LEFT_HIT'], i, 3, 8)

        
        
        if zomby_attack and not stop:
            zi = 0
            mob.heat = True
            mob.attk(hero)
            stop = True
            try:
                del hero_healthes[-1]
            except:
                print('Gameover')
                #hero.anim_loop(hero_anims['GAMEOVER_ANIM'], i, 12)
            
        if stop:
            if stop_timer < 40:
                hero_anims = color_change(hero_anims, rhero_anims)
                chek_see = False
                #if last_dir == 'LEFT':
                    #hero.anim_loop(ANIMATION_RIGHT_HIT, i, 3, 8)
                #if last_dir == 'RIGHT':
                    #hero.anim_loop(ANIMATION_RIGHT_HIT, i, 3, 8)
            else:
                stop_t = False
                hero_anims, rhero_anims = color_change_reverce(save_hero_anims, save_rhero_anims)
                hero.image = hero_anims['SIMPLE_RIGHT_STAY'][0]
                stop_timer = 0
                chek_see = True
                stop = False

        camera.update(hero)
        for e in entities:
            try:
                screen.blit(e.image, camera.apply(e))
            except:
                print(e.image)

        x_hh = 0
        y_hh = 5
        for h in hero_healthes:
            screen.blit(h.image, (x_hh, y_hh))
            x_hh += 43


        #================Hero=================                
        for e in pygame.event.get():           
            if e.type == QUIT:
                exit()            

                if e.key == K_DOWN:
                    if hero.rect.x >= doors[-1].rect.x - 40 and hero.rect.x <= doors[-1].rect.x + 40:
                        print('Здравствуйте! Я дверь') #Здравствуй! А я идиот, делающий игру на питоне
                        platforms = []
                        entities.empty()
                        entities.add(hero)
                        entities.add(mob)
                        lvl_generic(level_3, entities, platforms, doors)


                if e.key == K_ESCAPE:
                    menu()


        keys = pygame.key.get_pressed()
        for key in keys:
            if key != 0:
                stay_timer = 0
                break
        else:
            stay_timer += 1

        if gameover:
            pygame.display.update()
            continue

        if keys[pygame.K_LEFT] and not right:
            left = True
            right = False
            last_dir = "LEFT"
            hero.cur_anim = "MOVE"
        else:
            left = False
        if keys[pygame.K_RIGHT] and not left:
            right = True
            left = False
            last_dir = "RIGHT"
            hero.cur_anim = "MOVE"
        else:
            right = False

        if keys[pygame.K_z]:
            up = True
            hero.fall = True
            hero.cur_anim = "JUMP"
        else:
            up = False

        if keys[pygame.K_DOWN]:
            if hero.rect.x >= doors[-1].rect.x - 40 and hero.rect.x <= doors[-1].rect.x + 40:
                print('Здравствуйте! Я дверь') #Здравствуй! А я идиот, делающий игру на питоне
                platforms = []
                entities.empty()
                entities.add(hero)
                entities.add(mob)
                lvl_generic(level_3, entities, platforms, doors)
                
        if keys[pygame.K_x] and not hero.heat:
            i = 0
            hero.heat = True
            hero.cur_anim = "HEAT"
        if hero.heat and i >= len(hero_anims['LEFT_FIGHT']) * 5:
            hero.heat = False

        if hero.heat and (up or hero.fall) and i >= len(hero_anims['LEFT_AIRFIGHT']) * 10:
            hero.heat = False

        if left and not up:
            hero.anim_loop(hero_anims['LEFT_WALK'], i, 10)
        
        if right and not up:
            hero.anim_loop(hero_anims['RIGHT_WALK'], i, 10)

        if (up or hero.fall) and last_dir == "LEFT":
            hero.anim_loop(hero_anims['LEFT_FALL'], i, 4, 8)
            if hero.heat:
                hero.anim_loop(hero_anims['LEFT_AIRFIGHT'], i, 4, 8)
        if (up or hero.fall) and last_dir == "RIGHT":
            hero.anim_loop(hero_anims['RIGHT_FALL'], i, 4, 8)
            if hero.heat:
                hero.anim_loop(hero_anims['RIGHT_AIRFIGHT'], i, 4, 8)

        if hero.heat and last_dir == "LEFT" and not(up or hero.fall):
            hero.anim_loop(hero_anims['LEFT_FIGHT'], i, 6)
            if hero.rect.x+20 <= mob.rect.x <=hero.rect.x+80:
                hero.attk(mob)
                mob.anim_loop(ANIMATION_MOB_RIGHT_HIT, zi, 3, 8 )
                zomby_attack = False
                print(mob.health)
        if hero.heat and last_dir == "RIGHT" and not(up or hero.fall):
            hero.anim_loop(hero_anims['RIGHT_FIGHT'], i, 6)
            if hero.rect.x-80 <= mob.rect.x <=hero.rect.x-20:
                hero.attk(mob)
                mob.anim_loop(ANIMATION_MOB_LEFT_HIT, zi, 3, 8 )
                zomby_attack = False
                print(mob.health)

        if not hero.fall and not hero.heat and not left and not right and last_dir == "LEFT":
            if stay_timer > 120:
                hero.anim_loop(hero_anims['LEFT_STAY'], i, 6, 8)
                if stay_timer > 168:
                    stay_timer = 0
            else:
                hero.image = hero_anims['SIMPLE_LEFT_STAY'][0]
            
        if not hero.fall and not hero.heat and not left and not right and last_dir == "RIGHT":
            if stay_timer > 120:
                hero.anim_loop(hero_anims['RIGHT_STAY'], i, 6, 8)
                if stay_timer > 168:
                    stay_timer = 0
            else:
                hero.image = hero_anims['SIMPLE_RIGHT_STAY'][0]

        
               
        pygame.display.update()

        

if __name__ == "__main__":
    menu_game()
    main()
