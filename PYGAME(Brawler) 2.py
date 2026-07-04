import pygame
import sys

pygame.init()

font=pygame.font.Font(None,74)

SCREEN_WIDTH=800
SCREEN_HEIGHT=600
FPS=60
PLAYER_WIDTH=150
PLAYER_HEIGHT=150
WHITE=(255,255,255)
RED=(255,0,0)
BLUE=(0,0,255)
BAR_WIDTH=200
BAR_HEIGHT=20
BAR_OFFSET=10
HEALTH_COLOR=(0,255,0)
HEALTH_BG_COLOR=(255,0,0)
PLAYER_SPEED=5
JUMP_STRENGTH=20
GRAVITY=1

screen=pygame.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
pygame.display.set_caption("Multiplayer Brawler")

class Player(pygame.sprite.Sprite):
    def __init__(self,image_path,x,y,controls):
        super().__init__()
        self.image=pygame.image.load(image_path).convert_alpha()
        self.image=pygame.transform.scale(self.image,(PLAYER_WIDTH,PLAYER_HEIGHT))
        self.rect=self.image.get_rect()
        self.original_image=self.image.copy()
        self.rect.x=x
        self.rect.y=y
        self.velocity_y=0
        self.on_ground=True
        self.health=100
        self.controls=controls
        self.is_attacking=False
        self.is_hit=False
        self.hit_timer=0
        self.blocking=False
        self.blocking_timer=0

    def take_damage(self,direction):
        if self.blocking:
            self.is_hit=False
        else:
            self.is_hit=True
        self.health-=1
        self.is_hit=True
        self.hit_timer=pygame.time.get_ticks()
        rebound_distance=20
        if direction=='left':
            self.rect.x+=rebound_distance
        elif direction=='right':
            self.rect.x-=rebound_distance
        elif direction=='up':
            self.rect.y+=rebound_distance
        elif directionn=='down':
            self.rect.y-=rebound_distance

    def update(self,players):
        keys=pygame.key.get_pressed()
        if keys[self.controls['left']]:
            self.rect.x-=PLAYER_SPEED
        if keys[self.controls['right']]:
            self.rect.x+=PLAYER_SPEED
        if keys[self.controls['jump']] and self.on_ground:
            self.velocity_y= -JUMP_STRENGTH
            self.on_ground=False
        self.velocity_y+=GRAVITY
        self.rect.y+=self.velocity_y
        if keys[self.controls['block']]:
            self.blocking=True
        else:
            self.blocking=False
        if self.rect.bottom>=SCREEN_HEIGHT:
            self.rect.bottom=SCREEN_HEIGHT
            self.velocity_y=0
            self.on_ground=True
        if keys[self.controls['attack']]:
            self.is_attacking=True
        else:
            self.is_attacking=False
        if self.rect.left<0:
            self.rect.left=0
        if self.rect.right>SCREEN_WIDTH:
            self.rect.right=SCREEN_WIDTH
        if self.is_hit:
            current_time=pygame.time.get_ticks()
            if current_time-self.hit_timer<300:
                self.image.fill((255,0,0),special_flags=pygame.BLEND_RGBA_MULT)
            else:
                self.image=self.original_image.copy()
                self.is_hit=False

    def attack(self):
        self.is_attacking=Trueself.image.fill((255,0,0))
        print("Attacking!   ")

    def attack(self,other_player):
        if self.is_attacking and self.rect.colliderect(other_player.rect):
            print("Attack landed!  ")
            other_player.health-=1

def display_health(screen,player1,player2):
    font=pygame.font.Font(None,36)
    health_text1=font.render(f"Player 1 Health:{player1.health}",True,WHITE)
    health_text2=font.render(f"Player 2 Health:{player2.health}",True,WHITE)
    screen.blit(health_text1,(10,40))
    screen.blit(health_text2,(SCREEN_WIDTH-230,40))

def display_game_over(screen,font):
    screen.fill(WHITE)
    game_over_text=font.render("Game Over",True,RED)
    text_rect=game_over_text.get_rect(center=(SCREEN_WIDTH//2,SCREEN_HEIGHT//2))
    screen.blit(game_over_text,text_rect)
    pygame.display.update()

    waiting=True
    while waiting:
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_r:
                    waiting=False
                    return 'restart'
                elif event.key==pygame.K_q:
                    pygame.quit()
                    sys.exit()
            
def check_game_over(player1,player2):
    if player1.health<=0 or player2.health<=0:
        return True
    return False

def draw_health_bars(screen,player1,player2):
    player1_health_ratio=player1.health/100
    pygame.draw.rect(screen,HEALTH_BG_COLOR,(BAR_OFFSET,BAR_OFFSET,BAR_WIDTH,BAR_HEIGHT))
    pygame.draw.rect(screen,HEALTH_COLOR,(BAR_OFFSET,BAR_OFFSET,BAR_WIDTH*player1_health_ratio,BAR_HEIGHT))

    player2_health_ratio=player2.health/100
    pygame.draw.rect(screen,HEALTH_BG_COLOR,(SCREEN_WIDTH-BAR_WIDTH-BAR_OFFSET,BAR_OFFSET,BAR_WIDTH,BAR_HEIGHT))
    pygame.draw.rect(screen,HEALTH_COLOR,(SCREEN_WIDTH-BAR_WIDTH-BAR_OFFSET,BAR_OFFSET,BAR_WIDTH*player2_health_ratio,BAR_HEIGHT))

controls_p1={'left':pygame.K_a,'right':pygame.K_d,'jump':pygame.K_w,'attack':pygame.K_SPACE,'block':pygame.K_f}
controls_p2={"left":pygame.K_LEFT,'right':pygame.K_RIGHT,'jump':pygame.K_UP,'attack':pygame.K_KP0,'block':pygame.K_RSHIFT}

player1_image_path="C:\\Users\\Soumyadeep\\Desktop\\My Game\\brawler blue wo bg.png"
player2_image_path="C:\\Users\\Soumyadeep\\Desktop\\My Game\\brawler orange wo bg.png"
background_image_path="C:\\Users\\Soumyadeep\\Desktop\\My Game\\background image.png"

background_image=pygame.image.load(background_image_path).convert_alpha()

background_image=pygame.transform.scale(background_image,(SCREEN_WIDTH,SCREEN_HEIGHT))

player1=Player(player1_image_path,100,SCREEN_HEIGHT-100,controls_p1)
player2=Player(player2_image_path,600,SCREEN_HEIGHT-100,controls_p2)

players=pygame.sprite.Group()
players.add(player1)
players.add(player2)

clock=pygame.time.Clock()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False

    if player1.rect.colliderect(player2.rect) and player1.is_attacking:
        player2.take_damage('left')
    if player2.rect.colliderect(player1.rect) and player2.is_attacking:
        player1.take_damage('right')
    
    if check_game_over(player1,player2):
        result=display_game_over(screen,font)
        if result=='restart':
            player1.health=100
            player2.health=100
            player1.rect.topleft=(100,SCREEN_HEIGHT-100)
            player2.rect.topleft=(600,SCREEN_HEIGHT-100)
            continue
        else:
            running=False

    screen.blit(background_image,(0,0))

    player1.update(players)
    player2.update(players)

    player1.attack(player2)
    player2.attack(player1)

    players.draw(screen)

    draw_health_bars(screen,player1,player2)

    display_health(screen,player1,player2)

    pygame.display.update()
    clock.tick(FPS)

pygame.quit()
