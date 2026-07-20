from pygame import *


FPS = 60

WIN_WIDTH = 1360 
WIN_HEIGHT = 764

DISPLAY = (WIN_WIDTH, WIN_HEIGHT) 
BACKGROUND_COLOR = "#E0FFFF"

PLATFORM_WIDTH = 40
PLATFORM_HEIGHT = 40
PLATFORM_COLOR = "#FF6262"

MOVE_SPEED = 6
WIDTH = 60
HEIGHT = 95

COLOR =  "#191970"

ZWIDTH = 80
ZHEIGHT = 115


JUMP_POWER = 10
GRAVITY = 0.35

hero_anims = {}
rhero_anims = {}

#////////////////////ANIMATION_HERO////////////////////

#=======Walk=======
ANIMATION_LEFT_WALK = [image.load("hero/hero_walk_left_1.png"),
                       image.load("hero/hero_walk_left_2.png"),
                       image.load("hero/hero_walk_left_3.png"),
                       image.load("hero/hero_walk_left_4.png"),
                       image.load("hero/hero_walk_left_5.png"),
                       image.load("hero/hero_walk_left_6.png"),
                       image.load("hero/hero_walk_left_7.png"),
                       image.load("hero/hero_walk_left_8.png"),
                       image.load("hero/hero_walk_left_9.png"),
                       image.load("hero/hero_walk_left_10.png")]
ANIMATION_RIGHT_WALK = [image.load("hero/hero_walk_right_1.png"),
                        image.load("hero/hero_walk_right_2.png"),
                        image.load("hero/hero_walk_right_3.png"),
                        image.load("hero/hero_walk_right_4.png"),
                        image.load("hero/hero_walk_right_5.png"),
                        image.load("hero/hero_walk_right_6.png"),
                        image.load("hero/hero_walk_right_7.png"),
                        image.load("hero/hero_walk_right_8.png"),
                        image.load("hero/hero_walk_right_9.png"),
                        image.load("hero/hero_walk_right_10.png")]
hero_anims['LEFT_WALK'] = ANIMATION_LEFT_WALK
hero_anims['RIGHT_WALK'] = ANIMATION_RIGHT_WALK

#=======Fall=======
ANIMATION_LEFT_FALL = [image.load("hero/hero_fall_left_1.png"),
                        image.load("hero/hero_fall_left_2.png"),
                        image.load("hero/hero_fall_left_3.png"),
                        image.load("hero/hero_fall_left_4.png")]
ANIMATION_RIGHT_FALL = [image.load("hero/hero_fall_right_1.png"),
                        image.load("hero/hero_fall_right_2.png"),
                        image.load("hero/hero_fall_right_3.png"),
                        image.load("hero/hero_fall_right_4.png")]
hero_anims['LEFT_FALL'] = ANIMATION_LEFT_FALL
hero_anims['RIGHT_FALL'] = ANIMATION_RIGHT_FALL

#=======Stay=======
ANIMATION_LEFT_STAY = [image.load("hero/hero_stay_left_1.png"),
                        image.load("hero/hero_stay_left_2.png"),
                        image.load("hero/hero_stay_left_3.png"),
                        image.load("hero/hero_stay_left_4.png"),
                        image.load("hero/hero_stay_left_5.png"),
                        image.load("hero/hero_stay_left_6.png")]
ANIMATION_RIGHT_STAY = [image.load("hero/hero_stay_right_1.png"),
                        image.load("hero/hero_stay_right_2.png"),
                        image.load("hero/hero_stay_right_3.png"),
                        image.load("hero/hero_stay_right_4.png"),
                        image.load("hero/hero_stay_right_5.png"),
                        image.load("hero/hero_stay_right_6.png")]

hero_anims['LEFT_STAY'] = ANIMATION_LEFT_STAY
hero_anims['RIGHT_STAY'] = ANIMATION_RIGHT_STAY

#_simple_
SIMPLE_LEFT_STAY = [image.load("hero/hero_stay_left.png")]
SIMPLE_RIGHT_STAY = [image.load("hero/hero_stay_right.png")]
hero_anims['SIMPLE_LEFT_STAY'] = SIMPLE_LEFT_STAY
hero_anims['SIMPLE_RIGHT_STAY'] = SIMPLE_RIGHT_STAY

#=======Fight=======
ANIMATION_LEFT_FIGHT = [image.load("hero/hero_fight_left_1.png"),
                           image.load("hero/hero_fight_left_2.png"),
                           image.load("hero/hero_fight_left_3.png"),
                           image.load("hero/hero_fight_left_4.png"),
                           image.load("hero/hero_fight_left_5.png"),
                           image.load("hero/hero_fight_left_6.png")]
ANIMATION_RIGHT_FIGHT = [image.load("hero/hero_fight_right_1.png"),
                           image.load("hero/hero_fight_right_2.png"),
                           image.load("hero/hero_fight_right_3.png"),
                           image.load("hero/hero_fight_right_4.png"),
                           image.load("hero/hero_fight_right_5.png"),
                           image.load("hero/hero_fight_right_6.png")]
hero_anims['LEFT_FIGHT'] = ANIMATION_LEFT_FIGHT
hero_anims['RIGHT_FIGHT'] = ANIMATION_RIGHT_FIGHT

#__air__
ANIMATION_LEFT_AIRFIGHT = [image.load("hero/hero_airfight_left_1.png"),
                              image.load("hero/hero_airfight_left_2.png"),
                              image.load("hero/hero_airfight_left_3.png"),
                              image.load("hero/hero_airfight_left_4.png")]
ANIMATION_RIGHT_AIRFIGHT = [image.load("hero/hero_airfight_right_1.png"),
                               image.load("hero/hero_airfight_right_2.png"),
                               image.load("hero/hero_airfight_right_3.png"),
                               image.load("hero/hero_airfight_right_4.png")]
hero_anims['LEFT_AIRFIGHT'] = ANIMATION_LEFT_AIRFIGHT
hero_anims['RIGHT_AIRFIGHT'] = ANIMATION_RIGHT_AIRFIGHT

#=======Hit=======
ANIMATION_LEFT_HIT = [image.load("hero/hero_hit_left.png"),
                      image.load("hero/hero_hit_left.png"),
                      image.load("hero/hero_hit_left.png")]
ANIMATION_RIGHT_HIT = [image.load("hero/hero_hit_right.png"),
                       image.load("hero/hero_hit_right.png"),
                       image.load("hero/hero_hit_right.png")]
hero_anims['LEFT_HIT'] = ANIMATION_LEFT_HIT
hero_anims['RIGHT_HIT'] = ANIMATION_RIGHT_HIT

#========Gameover======
ANIMATION_GAME_OVER = [image.load("hero/gameover_left_1.png"),
                      image.load("hero/gameover_left_2.png"),
                      image.load("hero/gameover_left_3.png"),
                      image.load("hero/gameover_left_4.png"),
                      image.load("hero/gameover_left_5.png"),
                      image.load("hero/gameover_left_6.png"),
                      image.load("hero/gameover_left_7.png"),
                      image.load("hero/gameover_left_8.png"),
                      image.load("hero/gameover_left_9.png"),
                      image.load("hero/gameover_left_10.png"),
                      image.load("hero/gameover_left_11.png"),
                      image.load("hero/gameover_left_12.png"),
                      image.load("hero/gameover_left_13.png"),
                      image.load("hero/gameover_left_14.png")]
hero_anims['GAMEOVER_ANIM'] = ANIMATION_GAME_OVER

#////////////////////////////////////////////////////////////
#////////////////////ANIMATION_RHERO////////////////////

#=======Walk=======
R_ANIMATION_LEFT_WALK = [image.load("red_hero/rhero_walk_left_1.png"),
                       image.load("red_hero/rhero_walk_left_2.png"),
                       image.load("red_hero/rhero_walk_left_3.png"),
                       image.load("red_hero/rhero_walk_left_4.png"),
                       image.load("red_hero/rhero_walk_left_5.png"),
                       image.load("red_hero/rhero_walk_left_6.png"),
                       image.load("red_hero/rhero_walk_left_7.png"),
                       image.load("red_hero/rhero_walk_left_8.png"),
                       image.load("red_hero/rhero_walk_left_9.png"),
                       image.load("red_hero/rhero_walk_left_10.png")]
R_ANIMATION_RIGHT_WALK = [image.load("red_hero/rhero_walk_right_1.png"),
                        image.load("red_hero/rhero_walk_right_2.png"),
                        image.load("red_hero/rhero_walk_right_3.png"),
                        image.load("red_hero/rhero_walk_right_4.png"),
                        image.load("red_hero/rhero_walk_right_5.png"),
                        image.load("red_hero/rhero_walk_right_6.png"),
                        image.load("red_hero/rhero_walk_right_7.png"),
                        image.load("red_hero/rhero_walk_right_8.png"),
                        image.load("red_hero/rhero_walk_right_9.png"),
                        image.load("red_hero/rhero_walk_right_10.png")]
rhero_anims['LEFT_WALK'] = R_ANIMATION_LEFT_WALK
rhero_anims['RIGHT_WALK'] = R_ANIMATION_RIGHT_WALK


#=======Fall=======
R_ANIMATION_LEFT_FALL = [image.load("red_hero/rhero_fall_left_1.png"),
                        image.load("red_hero/rhero_fall_left_2.png"),
                        image.load("red_hero/rhero_fall_left_3.png"),
                        image.load("red_hero/rhero_fall_left_4.png")]
R_ANIMATION_RIGHT_FALL = [image.load("red_hero/rhero_fall_right_1.png"),
                        image.load("red_hero/rhero_fall_right_2.png"),
                        image.load("red_hero/rhero_fall_right_3.png"),
                        image.load("red_hero/rhero_fall_right_4.png")]
rhero_anims['LEFT_FALL'] = R_ANIMATION_LEFT_FALL
rhero_anims['RIGHT_FALL'] = R_ANIMATION_RIGHT_FALL

#=======Stay=======
R_ANIMATION_LEFT_STAY = [image.load("red_hero/rhero_stay_left_1.png"),
                        image.load("red_hero/rhero_stay_left_2.png"),
                        image.load("red_hero/rhero_stay_left_3.png"),
                        image.load("red_hero/rhero_stay_left_4.png"),
                        image.load("red_hero/rhero_stay_left_5.png"),
                        image.load("red_hero/rhero_stay_left_6.png")]
R_ANIMATION_RIGHT_STAY = [image.load("red_hero/rhero_stay_right_1.png"),
                        image.load("red_hero/rhero_stay_right_2.png"),
                        image.load("red_hero/rhero_stay_right_3.png"),
                        image.load("red_hero/rhero_stay_right_4.png"),
                        image.load("red_hero/rhero_stay_right_5.png"),
                        image.load("red_hero/rhero_stay_right_6.png")]
rhero_anims['LEFT_STAY'] = R_ANIMATION_LEFT_STAY
rhero_anims['RIGHT_STAY'] = R_ANIMATION_RIGHT_STAY

#_simple_
R_SIMPLE_LEFT_STAY = [image.load("red_hero/rhero_stay_left.png")]
R_SIMPLE_RIGHT_STAY = [image.load("red_hero/rhero_stay_right.png")]
rhero_anims['SIMPLE_LEFT_STAY'] = R_SIMPLE_RIGHT_STAY
rhero_anims['SIMPLE_RIGHT_STAY'] = R_SIMPLE_RIGHT_STAY

#=======Fight=======
R_ANIMATION_LEFT_FIGHT = [image.load("red_hero/rhero_fight_left_1.png"),
                           image.load("red_hero/rhero_fight_left_2.png"),
                           image.load("red_hero/rhero_fight_left_3.png"),
                           image.load("red_hero/rhero_fight_left_4.png"),
                           image.load("red_hero/rhero_fight_left_5.png"),
                           image.load("red_hero/rhero_fight_left_6.png")]
R_ANIMATION_RIGHT_FIGHT = [image.load("red_hero/rhero_fight_right_1.png"),
                           image.load("red_hero/rhero_fight_right_2.png"),
                           image.load("red_hero/rhero_fight_right_3.png"),
                           image.load("red_hero/rhero_fight_right_4.png"),
                           image.load("red_hero/rhero_fight_right_5.png"),
                           image.load("red_hero/rhero_fight_right_6.png")]
rhero_anims['LEFT_FIGHT'] = R_ANIMATION_LEFT_FIGHT
rhero_anims['RIGHT_FIGHT'] = R_ANIMATION_RIGHT_FIGHT

#__air__
R_ANIMATION_LEFT_AIRFIGHT = [image.load("red_hero/rhero_airfight_left_1.png"),
                              image.load("red_hero/rhero_airfight_left_2.png"),
                              image.load("red_hero/rhero_airfight_left_3.png"),
                              image.load("red_hero/rhero_airfight_left_4.png")]
R_ANIMATION_RIGHT_AIRFIGHT = [image.load("red_hero/rhero_airfight_right_1.png"),
                               image.load("red_hero/rhero_airfight_right_2.png"),
                               image.load("red_hero/rhero_airfight_right_3.png"),
                               image.load("red_hero/rhero_airfight_right_4.png")]
rhero_anims['LEFT_AIRFIGHT'] = R_ANIMATION_LEFT_AIRFIGHT
rhero_anims['RIGHT_AIRFIGHT'] = R_ANIMATION_RIGHT_AIRFIGHT

#=======Hit=======
R_ANIMATION_LEFT_HIT = [image.load("red_hero/rhero_hit_left.png"),
                      image.load("red_hero/rhero_hit_left.png"),
                      image.load("red_hero/rhero_hit_left.png")]
R_ANIMATION_RIGHT_HIT = [image.load("red_hero/rhero_hit_right.png"),
                       image.load("red_hero/rhero_hit_right.png"),
                       image.load("red_hero/rhero_hit_right.png")]
rhero_anims['LEFT_HIT'] = R_ANIMATION_LEFT_HIT
rhero_anims['RIGHT_HIT'] = R_ANIMATION_RIGHT_HIT

#////////////////////////////////////////////////////////////
#////////////////////ANIMATION_ВРАГИ////////////////////
#
#
#|||||ZOMBY|||||
#=======Walk=======
ANIMATION_MOB_LEFT_WALK = [image.load("mobs/mob_walk_left_1.png"),
                           image.load("mobs/mob_walk_left_2.png"),
                           image.load("mobs/mob_walk_left_3.png"),
                           image.load("mobs/mob_walk_left_4.png"),
                           image.load("mobs/mob_walk_left_5.png"),
                           image.load("mobs/mob_walk_left_6.png")]
ANIMATION_MOB_RIGHT_WALK = [image.load("mobs/mob_walk_right_1.png"),
                            image.load("mobs/mob_walk_right_2.png"),
                            image.load("mobs/mob_walk_right_3.png"),
                            image.load("mobs/mob_walk_right_4.png"),
                            image.load("mobs/mob_walk_right_5.png"),
                            image.load("mobs/mob_walk_right_6.png")]

#=======Fight=======
ANIMATION_MOB_LEFT_FIGHT = [image.load("mobs/mob_fight_left_1.png"),
                           image.load("mobs/mob_fight_left_2.png"),
                           image.load("mobs/mob_fight_left_3.png"),
                           image.load("mobs/mob_fight_left_4.png")]
ANIMATION_MOB_RIGHT_FIGHT = [image.load("mobs/mob_fight_right_1.png"),
                            image.load("mobs/mob_fight_right_2.png"),
                            image.load("mobs/mob_fight_right_3.png"),
                            image.load("mobs/mob_fight_right_4.png")]
#=======Hit=======
ANIMATION_MOB_LEFT_HIT = [image.load("mobs/mob_hit_left.png"),
                           image.load("mobs/mob_hit_left.png"),
                           image.load("mobs/mob_hit_left.png")]
ANIMATION_MOB_RIGHT_HIT = [image.load("mobs/mob_hit_right.png"),
                            image.load("mobs/mob_hit_right.png"),
                            image.load("mobs/mob_hit_right.png")]

#////////////////////ANIMATION_OBLEKTS////////////////////
ANIMATION_LAMP = [image.load("lamp/lamp_1.png"),
                  image.load("lamp/lamp_2.png"),
                  image.load("lamp/lamp_3.png"),
                  image.load("lamp/lamp_4.png"),
                  image.load("lamp/lamp_5.png"),
                  image.load("lamp/lamp_6.png"),
                  image.load("lamp/lamp_7.png"),
                  image.load("lamp/lamp_8.png"),
                  image.load("lamp/lamp_9.png"),
                  image.load("lamp/lamp_10.png")]
ANIMATION_LAMP_FIRE = [image.load("lamp/lamp_fire_1.png"),
                       image.load("lamp/lamp_fire_2.png"),
                       image.load("lamp/lamp_fire_3.png"),
                       image.load("lamp/lamp_fire_4.png"),
                       image.load("lamp/lamp_fire_5.png"),
                       image.load("lamp/lamp_fire_6.png"),
                       image.load("lamp/lamp_fire_7.png"),
                       image.load("lamp/lamp_fire_8.png"),
                       image.load("lamp/lamp_fire_9.png"),
                       image.load("lamp/lamp_fire_10.png")]
rhero_anims[':)'] = ':)'
save_hero_anims = hero_anims
save_rhero_anims = rhero_anims
def color_change(a, b):
    return b
def color_change_reverce(c, d):
    return c, d
