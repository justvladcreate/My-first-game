import pygame
import os

class Animation():
    def __init__(self, imageList):
        self.imageList = imageList
        self.imageIndex = 0
        self.animationTimer = 0
        self.animationSpeed = 8
        # print(self.imageList)
    def update(self, object_state, object_prev_state):
        # print(self.imageIndex, self.animationTimer, player_state, player_prev_state)
        if object_state != object_prev_state:
            self.imageIndex = 0
        self.animationTimer += 1
        if self.animationTimer >= self.animationSpeed:
            self.animationTimer = 0
            self.imageIndex += 1
            if self.imageIndex > len(self.imageList) - 1:
                self.imageIndex = 0
    def draw(self, screen, x, y, flipX, flipY):
        screen.blit(pygame.transform.flip(self.imageList[self.imageIndex],flipX, flipY), (x, y))

def draw_text(t, x, y, shadow, type):
    match type:
        case 'small': font = font_small
        case 'medium': font = font_medium
        case 'big': font = font_big
        
    if shadow:
        screen.blit(font.render(t, True, BLACK), font.render(t, True, BLACK).get_rect(topleft=(x+3,y+3)))
    screen.blit(font.render(t, True, WHITE), font.render(t, True, WHITE).get_rect(topleft=(x,y)))
        
def restart():
    global enemies
    global coins


    spawn_player()
    enemies = spawn_enemies()
    coins = spawn_coins()

def spawn_enemies():
    return [
    {
        'hitbox': pygame.Rect(grid_size[0]*20,grid_size[1]*8+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*14,grid_size[1]*8+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*31,grid_size[1]*2+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*35,grid_size[1]*8+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*49,grid_size[1]*4+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*54,grid_size[1]*3+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*64,grid_size[1]*5+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*66,grid_size[1]*7+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    },
    
    {
        'hitbox': pygame.Rect(grid_size[0]*68,grid_size[1]*6+5,48,48),
        'state': 'idle',
        'animations':  {
            'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
            'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
        },
        'death_timer': 0
    }
]

def spawn_platforms():
    return {
    'grass': [pygame.Rect(0,grid_size[1]*9,grid_size[0]*100,grid_size[1]*1),
              pygame.Rect(-grid_size[0]*10,grid_size[1],grid_size[0]*10,grid_size[1]*1),
              pygame.Rect(grid_size[0]*30,grid_size[1]*3,grid_size[0]*4,grid_size[1]*1),
              pygame.Rect(grid_size[0]*29,grid_size[1]*7,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*26,grid_size[1]*5,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*40,grid_size[1]*8,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*39,grid_size[1]*2,grid_size[0]*3,grid_size[1]*1),
              pygame.Rect(grid_size[0]*43,grid_size[1]*6,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*47,grid_size[1]*6,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*49,grid_size[1]*5,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*52,grid_size[1]*4,grid_size[0]*4,grid_size[1]*1),
              pygame.Rect(grid_size[0]*56,grid_size[1]*2,grid_size[0]*2,grid_size[1]*1)],

    'dirt': [pygame.Rect(0,grid_size[1]*10,grid_size[0]*100,grid_size[1]*4),
              pygame.Rect(-grid_size[0]*10,grid_size[1]*2,grid_size[0]*10,grid_size[1]*12),
              pygame.Rect(grid_size[0]*30,grid_size[1]*4,grid_size[0]*4,grid_size[1]*5),
              pygame.Rect(grid_size[0]*52,grid_size[1]*5,grid_size[0]*4,grid_size[1]*4),
              pygame.Rect(grid_size[0]*56,grid_size[1]*3,grid_size[0]*2,grid_size[1]*6),
              pygame.Rect(grid_size[0]*62,grid_size[1]*-10,grid_size[0]*20,grid_size[1]*12),
              pygame.Rect(grid_size[0]*64,grid_size[1]*6,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*68,grid_size[1]*7,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*69,grid_size[1]*5,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*66,grid_size[1]*4,grid_size[0]*1,grid_size[1]*1),
              pygame.Rect(grid_size[0]*66,grid_size[1]*8,grid_size[0]*1,grid_size[1]*1)]
}

def spawn_coins():
    return [
    pygame.Rect(grid_size[0]*21,grid_size[1]*4,grid_size[0],grid_size[1]),
    pygame.Rect(grid_size[0]*40,grid_size[1]*1,grid_size[0],grid_size[1]),
    pygame.Rect(grid_size[0]*51,grid_size[1]*8,grid_size[0],grid_size[1]),
    pygame.Rect(grid_size[0]*66,grid_size[1]*3,grid_size[0],grid_size[1])

]


def spawn_player():
    global player_width
    global player_height
    global player_rect_width
    global player_rect_height
    global player_y_void

    global player_x
    global player_y 

    global player_x_velocity
    global player_x_max_velocity
    global player_x_acceleration
    global player_max_running_speed
    global player_friction
    global player_drag


    global player_jump_strenght
    global player_max_jump_height

    global player_y_velocity
    global player_y_max_velocity
    global player_y_acceleration

    global player_roll_time
    global player_roll_timer
    global player_hurt_time
    global player_hurt_timer
    global player_invulnerability_time
    global player_invulnerability_timer

    global player_state
    global player_prev_state
    global player_orientation

    global player_animation_tick
    global player_animation_current_frame
    global player_animation_timer

    global player_is_hurt
    global player_is_rolling
    global player_is_able_to_jump
    global player_on_ground

    global player_y_last_time_on_ground
    global player_combo

    global camera_offset

    global camera_speed
    global camera_acceleration
    global lives
    global score

    player_width = 32
    player_height = 48
    player_rect_width = player_width + 16
    player_rect_height = player_height
    player_y_void = 500

    player_x = 300
    player_y = 300

    player_x_velocity = 0
    player_x_max_velocity = 6
    player_x_acceleration = 2
    player_max_running_speed = 4
    player_friction = 0.5
    player_drag = 0.1

    player_jump_strenght = 5
    player_max_jump_height = 80

    player_y_velocity = 10
    player_y_max_velocity = 10
    player_y_acceleration = 0.2

    player_roll_time = 25
    player_roll_timer = 0
    player_hurt_time = 30
    player_hurt_timer = 0
    player_invulnerability_time = 60
    player_invulnerability_timer = 0

    player_state = 'idle'
    player_prev_state = 'idle'
    player_orientation = 'right'

    player_animation_tick = 5
    player_animation_current_frame = 0
    player_animation_timer = player_animation_tick

    player_is_hurt = False
    player_is_rolling = False
    player_is_able_to_jump = False
    player_on_ground = False

    player_y_last_time_on_ground = 0
    player_combo = 0

    #camera
    camera_offset = [0, 0]

    camera_speed = 0
    camera_acceleration = 1

    score = 0
    lives = 3



def load_main_menu():
    global game_state
    pygame.mixer.music.stop()
    pygame.mixer.music.load(music_dir+'menu_song.mp3')
    pygame.mixer.music.play(loops=-1)
    game_state = 'main_menu'

def loading_screen():
    draw_text('Загрузка...',SCREEN_SIZE[0]-220, SCREEN_SIZE[1]-50, False, 'medium')
    pygame.display.update()


# constants
SCREEN_SIZE = [960, 540]
BLACK = (0,0,0)
WHITE = (255,255,255)

assets_dir = str(os.path.dirname(os.path.abspath(__file__))+'\\assets\\')
background_dir = str(assets_dir+'backgrounds\\')
sprite_dir = str(assets_dir+'sprites\\')
sounds_dir = str(assets_dir+'sounds\\')
music_dir = str(assets_dir+'music\\')
fonts_dir = str(assets_dir+'fonts\\')
icons_dir = str(sprite_dir+'icons\\')

# init
pygame.init()
pygame.mixer.init()

screen = pygame.display.set_mode(SCREEN_SIZE,pygame.RESIZABLE,pygame.SCALED)
screen_tmp = pygame.Surface(SCREEN_SIZE)
pygame.display.set_caption('Приключения рыцаря')
pygame.display.set_icon(pygame.image.load(icons_dir+"\\window.png").convert_alpha())
screen.set_alpha(None)
clock = pygame.time.Clock()

game_state = 'main_menu'


#fonts
font_small = pygame.font.Font(fonts_dir+'font_over.otf', 16)
font_medium = pygame.font.Font(fonts_dir+'font_over.otf', 24)
font_big = pygame.font.Font(fonts_dir+'font_over.otf', 48)


# loading
loading_screen()

# icons

back_icon_rect = pygame.Rect(SCREEN_SIZE[0]-120,80, 64, 64)
back_icon = pygame.transform.scale(pygame.image.load(icons_dir+"back.png").convert_alpha(), (32, 32))

finish_line = pygame.transform.scale(pygame.image.load(sprite_dir+"finish_line.png").convert_alpha(), (64, 340))

# sounds
sound_icon = pygame.Rect(20,SCREEN_SIZE[1]-100, 64, 64)
sound_on_icon = pygame.transform.scale(pygame.image.load(icons_dir+"sound_on.png").convert_alpha(), (32, 32))
sound_off_icon = pygame.transform.scale(pygame.image.load(icons_dir+"sound_off.png").convert_alpha(), (32, 32))
sound = True

sound_volume = 0.5

sound_enemy_hurt = pygame.mixer.Sound(sounds_dir+'enemy_hurt.wav')
sound_player_hurt = pygame.mixer.Sound(sounds_dir+'player_hurt.wav')
sound_coin = pygame.mixer.Sound(sounds_dir+'coin.wav')
sound_jump = pygame.mixer.Sound(sounds_dir+'jump.wav')
sound_roll = pygame.mixer.Sound(sounds_dir+'roll.wav')
sound_click = pygame.mixer.Sound(sounds_dir+'click.wav')
sound_death = pygame.mixer.Sound(sounds_dir+'death.wav')
sound_win = pygame.mixer.Sound(sounds_dir+'win.wav')

sound_enemy_hurt.set_volume(sound_volume)
sound_player_hurt.set_volume(sound_volume)
sound_coin.set_volume(sound_volume)
sound_jump.set_volume(sound_volume)
sound_roll.set_volume(sound_volume)
sound_click.set_volume(sound_volume)
sound_death.set_volume(sound_volume)

# music
music_volume = 0.2

# background

BLACK_SCREEN = pygame.Surface(SCREEN_SIZE, pygame.SRCALPHA)   # per-pixel alpha
BLACK_SCREEN.fill((0,0,0,80))                         # notice the alpha value in the color

# print([SCREEN_SIZE[i]*2 for i in range(0,2)])

# background = pygame.transform.scale(pygame.image.load(background_dir+"clouds.png").convert_alpha(),SCREEN_SIZE)
background = [pygame.transform.scale(pygame.image.load(background_dir+"clouds\\layers\\layer_"+str(i)+".png").convert_alpha(),[SCREEN_SIZE[i]*2 for i in range(0,2)]) for i in range(1,10)]
menu_background = [pygame.transform.scale(pygame.image.load(background_dir+"mountains\\layers\\layer_"+str(i)+".png").convert_alpha(),[SCREEN_SIZE[i]*1.1 for i in range(0,2)]) for i in range(1,8)]
win_background = [pygame.transform.scale(pygame.image.load(background_dir+"night_forest\\layers\\layer_"+str(i)+".png").convert_alpha(),[SCREEN_SIZE[i]*1.1 for i in range(0,2)]) for i in range(1,9)]
# menu_background = pygame.transform.scale(pygame.image.load(background_dir+"mountains\\bg.png").convert_alpha(),SCREEN_SIZE)

# player

player_image = pygame.image.load(sprite_dir+"knight\\idle_1.png").convert_alpha()
spawn_player()

player_animations = {
    'idle' : Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"knight\\idle_"+str(i)+".png").convert_alpha(), (player_rect_width+48, player_rect_height+48)) for i in range(1,5)]),
    'run' : Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"knight\\run_"+str(i)+".png").convert_alpha(), (player_rect_width+48, player_rect_height+48)) for i in range(1,16)]),
    'hurt' : Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"knight\\hurt_"+str(i)+".png").convert_alpha(), (player_rect_width+48, player_rect_height+48)) for i in range(3,5)]),
    'death' : Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"knight\\death_"+str(i)+".png").convert_alpha(), (player_rect_width+48, player_rect_height+48)) for i in range(1,5)]),
    'roll' : Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"knight\\roll_"+str(i)+".png").convert_alpha(), (player_rect_width+48, player_rect_height+48)) for i in range(4,8)])
}


# platforms

grid_size = [48, 48]
tiles = {
    'grass': pygame.transform.scale(pygame.image.load(sprite_dir+"tiles\\tile_1.png").convert_alpha(), grid_size),
    'dirt': pygame.transform.scale(pygame.image.load(sprite_dir+"tiles\\tile_13.png").convert_alpha(), grid_size)
}
platforms = spawn_platforms()

# coins
coin_image = pygame.transform.scale(pygame.image.load(sprite_dir+"coin\\coin_1.png").convert_alpha(), (grid_size[0],grid_size[1]))

coin_animation = Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"coin\\coin_"+str(i)+".png").convert_alpha(), grid_size) for i in range(1,12)])

coins = spawn_coins()



# enemies

green_slime_height = 45
green_slime_animations = {
    'idle' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\idle_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
    'spawn' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\spawn_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
    'hurt' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\hurt_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)]),
    'death' :  Animation([pygame.transform.scale(pygame.image.load(sprite_dir+"enemies\\green_slime\\death_"+str(i)+".png").convert_alpha(), (42, green_slime_height)) for i in range(1,5)])
}


enemies = spawn_enemies()
enemy_death_time = 20


# hearts
heart_image = pygame.transform.scale(pygame.image.load(sprite_dir+"heart.png").convert_alpha(), (60, 60))


# music
music = True
music_icon = pygame.Rect(120,SCREEN_SIZE[1]-100, 64, 64)

music_on_icon = pygame.transform.scale(pygame.image.load(icons_dir+"music_on.png").convert_alpha(), (32, 32))
music_off_icon = pygame.transform.scale(pygame.image.load(icons_dir+"music_off.png").convert_alpha(), (32, 32))

# bubble text

bubble_texts = []



# load
load_main_menu()
pygame.mixer.music.set_volume(music_volume)


running = True
while running:
    mouse_x, mouse_y = pygame.mouse.get_pos()
    
    
    for event in pygame.event.get():
        # print(event)
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == 13:
                if game_state == 'main_menu':
                    game_state = 'playing'
                    if sound: pygame.mixer.Sound.play(sound_click)
                    pygame.mixer.music.stop()
                    pygame.mixer.music.load(music_dir+'time_for_adventure.mp3')
                    pygame.mixer.music.play(loops=-1)
                    restart()
                    if not music: pygame.mixer.music.pause()
                if game_state == 'win':
                    load_main_menu()
            if event.key == 27:
                if game_state == 'playing':
                    game_state = 'pause'
                elif game_state == 'pause':
                    game_state = 'playing'
            if event.key == 114 and game_state == 'lose':
                game_state = 'playing'
                if sound: pygame.mixer.Sound.play(sound_click)
                restart()
            if event.key == 107 and game_state == 'playing':
                lives = 0
            
            
        if event.type == pygame.MOUSEBUTTONUP:
            if game_state == 'main_menu' or game_state == 'pause':
                if sound_icon.collidepoint(pygame.mouse.get_pos()):
                    if sound:
                        sound = False
                    elif not sound:
                        sound = True
                        pygame.mixer.Sound.play(sound_click)
                if music_icon.collidepoint(pygame.mouse.get_pos()):
                    if music:
                        pygame.mixer.music.pause()
                        music = False
                    elif not music:
                        pygame.mixer.music.unpause()
                        music = True
                        if sound: pygame.mixer.Sound.play(sound_click)
                if back_icon_rect.collidepoint(pygame.mouse.get_pos()):
                    if game_state == 'pause':
                        load_main_menu()
        
        if event.type == pygame.VIDEORESIZE:
            SCREEN_SIZE = event.size
            
            screen = pygame.display.set_mode(event.size,pygame.RESIZABLE)

    


    if game_state == 'main_menu':
        for b in menu_background:
            i = menu_background.index(b)
            screen.blit(b,(mouse_x*i*0.01-20,0+mouse_y*i*0.01))  

        if sound:
            screen.blit(sound_on_icon, (50,SCREEN_SIZE[1]-80))
        else:
            screen.blit(sound_off_icon, (50,SCREEN_SIZE[1]-80))

        if music:
            screen.blit(music_on_icon, (130,SCREEN_SIZE[1]-80))
        else:
            screen.blit(music_off_icon, (130,SCREEN_SIZE[1]-80))

        # screen.blit(menu_background, (0,0))
        draw_text('Приключения рыцаря',40, SCREEN_SIZE[1]//2+40, True, 'big')
        draw_text('Нажмите \'ENTER\', чтобы начать',40, SCREEN_SIZE[1]//2+100, True, 'medium')

    if game_state == 'pause':
        # print(screen_tmp)
        
        screen.blit(screen_tmp, (0,0))
        screen.blit(BLACK_SCREEN, (0,0))

        if sound:
            screen.blit(sound_on_icon, (50,SCREEN_SIZE[1]-80))
        else:
            screen.blit(sound_off_icon, (50,SCREEN_SIZE[1]-80))
        
        if music:
            screen.blit(music_on_icon, (130,SCREEN_SIZE[1]-80))
        else:
            screen.blit(music_off_icon, (130,SCREEN_SIZE[1]-80))
            
        screen.blit(back_icon, (SCREEN_SIZE[0]-100,100))
        
        draw_text('Пауза',player_x-30-camera_offset[0], player_y-camera_offset[1]-200, True, 'medium')
        pygame.mixer.music.set_volume(music_volume*0.5)

    if game_state == 'lose':
        pygame.mixer.music.set_volume(music_volume*0.8)
        draw_text('Вы проиграли',player_x-200-camera_offset[0], player_y-80-camera_offset[1], True, 'big')
        draw_text('\'R\' для рестарта',player_x-120-camera_offset[0], player_y-30-camera_offset[1], True, 'medium')

    if game_state == 'win':
        for b in win_background:
            i = win_background.index(b)
            screen.blit(b,(mouse_x*i*0.01-20,0+mouse_y*i*0.01))  
        draw_text('Вы прошли!   Ваш счёт:'+str(score),40, SCREEN_SIZE[1]//2+40, True, 'big')
        draw_text('Нажмите \'Enter\', чтобы вернуться в меню',40, SCREEN_SIZE[1]//2+80, True, 'medium')

    if game_state == 'playing':
        pygame.mixer.music.set_volume(music_volume)
        # gameloop

        #########
        # Input #
        #########



        # apply new coordinates
        new_player_x = player_x
        new_player_y = player_y

        #check if player moves
        player_is_running = False

        # player input
        keys = pygame.key.get_pressed()
        if not (keys[pygame.K_a] and keys[pygame.K_d]):
            if keys[pygame.K_a]:
                player_orientation = 'left'
                player_is_running = True
                player_x_velocity -= player_x_acceleration
            if keys[pygame.K_d]:
                player_orientation = 'right'
                player_is_running = True
                player_x_velocity += player_x_acceleration
        if keys[pygame.K_w] and player_is_able_to_jump:
            player_y_velocity = -player_jump_strenght
            if player_on_ground:  
                if sound: pygame.mixer.Sound.play(sound_jump)
                if player_is_rolling: player_jump_strenght = 8
                else: player_jump_strenght = 5
        if not keys[pygame.K_w] and player_is_able_to_jump and not player_on_ground:
            player_is_able_to_jump = False
        if keys[pygame.K_s] and not player_is_rolling and not player_is_hurt:
            if sound: pygame.mixer.Sound.play(sound_roll)
            player_is_rolling = True
            
            new_player_y += 24
            player_y_velocity = 5
            






        ##########
        # Update #
        ##########

        #check player_state
        player_prev_state = player_state

        if player_is_running:
            player_state = 'run'
        else:
            player_state = 'idle'
        if player_is_rolling:
            player_state = 'roll'
        if player_is_hurt:
            player_state = 'hurt'


        
        player_animations[player_state].update(player_state, player_prev_state)

        # horizontal movement

        #roll
        if player_is_rolling:
            if player_orientation == 'left':
                player_x_velocity -= 5
            elif player_orientation == 'right':
                player_x_velocity += 5
            player_roll_timer += 1
            player_height = 24

        if player_roll_timer >= player_roll_time and player_on_ground:
            player_is_rolling = False
            player_roll_timer = 0
            player_height = 48

            
            new_player_y -= 24

        # got hurt
        if player_is_hurt:

            if player_last_damage_x < player_x: player_x_velocity = 1
            if player_last_damage_x > player_x: player_x_velocity = -1
            if player_hurt_timer < 1 and player_is_rolling: player_roll_timer = player_roll_time
            player_hurt_timer += 1


        if player_hurt_timer >= player_hurt_time:
            player_is_hurt = False
            player_hurt_timer = 0
            player_invulnerability_timer = player_invulnerability_time

        

        if player_invulnerability_timer > 0:
            player_invulnerability_timer -=1
        




        # physics
        if player_x_velocity > 0:
            if abs(player_x_velocity) > player_x_max_velocity:
                player_x_velocity = player_x_max_velocity
            if player_on_ground:
                if not player_is_rolling and abs(player_x_velocity) > player_max_running_speed:
                    player_x_velocity = player_max_running_speed
                player_x_velocity -= player_friction

            else:
                player_x_velocity -= player_drag
                if not player_is_rolling and abs(player_x_velocity) > player_max_running_speed: player_x_velocity = player_max_running_speed

        if player_x_velocity < 0:
            if abs(player_x_velocity) > player_x_max_velocity:
                player_x_velocity = -player_x_max_velocity
            if player_on_ground:
                if not player_is_rolling and abs(player_x_velocity) > player_max_running_speed:
                    player_x_velocity = -player_max_running_speed
                player_x_velocity += player_friction

            else:
                player_x_velocity += player_drag
                if not player_is_rolling and abs(player_x_velocity) > player_max_running_speed: player_x_velocity = -player_max_running_speed



        if -0.5 < player_x_velocity < 0.5:
            player_x_velocity = 0


        #create new x position
        new_player_x += player_x_velocity

        new_player_rect = pygame.Rect(new_player_x,player_y,player_width,player_height)
        x_collision = False


        # check collision with walls
        for t in platforms:
            for p in platforms[t]:
                if p.colliderect(new_player_rect):
                    x_collision = True
                    break
            
        # apply new x position
        if not x_collision:
            player_x = new_player_x


        #vertical movement

        # create new y position


        if player_on_ground:
            player_y_last_time_on_ground = player_y
            player_combo = 0
        if player_y_last_time_on_ground - player_y >= player_max_jump_height:
            player_is_able_to_jump = False
            player_y_velocity += player_y_acceleration


        # check max speed
        if player_y_velocity > player_y_max_velocity:
            player_y_velocity = player_y_max_velocity
        if player_y_velocity < -player_y_max_velocity:
            player_y_velocity = -player_y_max_velocity


        player_y_velocity += player_y_acceleration


    
        new_player_y += player_y_velocity



        new_player_rect = pygame.Rect(player_x,new_player_y,player_width,player_height)
        y_collision = False
        player_on_ground = False

        # check collision with walls
        for t in platforms:
            for p in platforms[t]:
                if p.colliderect(new_player_rect):
                    y_collision = True
                    if p[1] > new_player_y:
                        player_y = p[1] - player_height
                        player_is_able_to_jump = True
                        player_on_ground = True
                    if p[1] < new_player_y:
                        player_is_able_to_jump = False
                        player_y_velocity = 1
                    break
            
        # check collision with enemies
        for e in enemies:
            i = enemies.index(e)
            if e['hitbox'].colliderect(new_player_rect):
                if not player_is_hurt and player_invulnerability_timer < 1 and not e['state'] == 'death':
            # print(player_y+player_height-player_y_velocity,  e['hitbox'].y)
                   if player_y+player_height-player_y_velocity > e['hitbox'].y: 
                        player_is_hurt = True
                        player_y_velocity = -2
                        if sound: pygame.mixer.Sound.play(sound_player_hurt)
                        lives -= 1
                        player_last_damage_x = e['hitbox'].x
                if player_y+player_height-player_y_velocity < e['hitbox'].y:
                    e['state'] = 'death'
                    if player_is_rolling: player_y_velocity = -8
                    else: player_y_velocity = -5

                    if sound: pygame.mixer.Sound.play(sound_enemy_hurt)

                    player_combo += 1
                    bubble_texts.append({"text": str(100*player_combo),
                                        "coords": [e['hitbox'].x+6, e['hitbox'].y-8],
                                        "timer": 20})
                    score += 100*player_combo
            if e['state'] == 'death':
                e['death_timer'] += 1
                if e['death_timer'] > enemy_death_time:
                    
                    del enemies[i]


        # apply new y position
        if not y_collision:
            player_y = new_player_y

        if player_y > player_y_void:
            lives = 0

        player_rect = pygame.Rect(player_x,new_player_y,player_width,player_height)

        # camera
        camera_new_offset = [player_x-SCREEN_SIZE[0]//2, player_y-SCREEN_SIZE[1]//2-30]
        if abs(player_x_velocity) > 1:
            camera_offset[0] = camera_offset[0] + (camera_new_offset[0] - camera_offset[0]) * 0.3 + player_x_velocity*2
        else:
            camera_offset[0] = camera_offset[0] + (camera_new_offset[0] - camera_offset[0]) * 0.1
        camera_offset[1] = camera_offset[1] + (camera_new_offset[1] - camera_offset[1]) * 0.1

        # coins
        coin_animation.update('idle', 'idle')

        for c in coins:
            if c.colliderect(player_rect):
                if sound: pygame.mixer.Sound.play(sound_coin)
                coins.remove(c)
                score += 50
                bubble_texts.append({"text": "50",
                                        "coords": [c.x+6, c.y-8],
                                        "timer": 20})
                

        #enemies


        for e in enemies:
            i = enemies.index(e)
            # print(e['animations'][e['state']])
            e['animations'][e['state']].update(e['state'], e['state'])



        if lives < 1:
            if sound: pygame.mixer.Sound.play(sound_death)
            game_state = 'lose'
        if player_x > 3500:
            game_state = 'win'
            player_x = 0
            if sound: pygame.mixer.Sound.play(sound_win)

        ########
        # Draw #
        ########

        # background
        # screen.blit(background,(0-camera_offset[0],-100-camera_offset[1]))  

        for b in background:
            i = background.index(b)
            # screen.blit(b,(0-player_x*i*0.01,-500))  
            screen.blit(b,(0-player_x*i*0.01,-500-player_y*i*0.01))  

        #platforms

        for t in platforms:
            for p in platforms[t]:
                for i in range(abs(p.width)//grid_size[0]):
                    for j in range(abs(p.height)//grid_size[1]):
                        if player_x-SCREEN_SIZE[0]//2-grid_size[0]*2 < p.x+i*grid_size[0] < player_x+SCREEN_SIZE[0]//2+grid_size[0]*2 and player_y-SCREEN_SIZE[1]//2-grid_size[0]*2 < p.y+(j+1)*grid_size[1] < player_y+SCREEN_SIZE[1]//2+grid_size[1]*2:
                            screen.blit(tiles[t],(p.x+i*grid_size[0]-camera_offset[0],p.y+j*grid_size[1]-camera_offset[1]))
                            # pygame.draw.rect(screen, BLACK, pygame.Rect(p.x-camera_offset[0], p.y-camera_offset[1],p.width,p.height))



        # coins
        for c in coins:
            coin_animation.draw(screen, c.x-camera_offset[0], c.y-camera_offset[1], False, False)

        # enemies
        for e in enemies:
            e['animations'][e['state']].draw(screen, e['hitbox'].x-camera_offset[0], e['hitbox'].y-camera_offset[1], True, False)

        # finish line
        screen.blit(finish_line, (3500-camera_offset[0], 90-camera_offset[1]))

        # player
        
        # pygame.draw.rect(screen, BLACK, pygame.Rect(new_player_rect.x-camera_offset[0], new_player_rect.y-camera_offset[1],new_player_rect.width,new_player_rect.height))

        player_image = player_animations[player_state]
        if player_invulnerability_timer % 2 == 0:
            if not player_is_rolling:
                if player_orientation == 'right':
                    player_image.draw(screen, player_x-32-camera_offset[0], player_y-32-camera_offset[1], False, False)
                elif player_orientation == 'left':
                    player_image.draw(screen, player_x-32-camera_offset[0], player_y-32-camera_offset[1], True, False)
            else:
                if player_orientation == 'right':
                    player_image.draw(screen, player_x-32-camera_offset[0], player_y-32-24-camera_offset[1], False, False)
                elif player_orientation == 'left':
                    player_image.draw(screen, player_x-32-camera_offset[0], player_y-32-24-camera_offset[1], True, False)
        #player information display

        # draw_text(str(keys),player_x-30-camera_offset[0], player_y-camera_offset[1], True)

        screen.blit(heart_image, (30, 30))
        draw_text(str(lives),100, 50, True, 'medium')

        screen.blit(coin_image, (200,30))
        draw_text(str(score),250, 50, True, 'medium')
        
        
        for b in bubble_texts:
            i = bubble_texts.index(b)
            draw_text(b['text'],b['coords'][0]-camera_offset[0], b['coords'][1]-camera_offset[1], True, 'small')
            b['timer'] = b['timer'] - 1
            b['coords'][1] = b['coords'][1] - 1
            if b['timer'] < 0: del bubble_texts[i]



        screen_tmp.blit(screen,(0,0))

            
    pygame.display.update()
    clock.tick(60)



pygame.quit()