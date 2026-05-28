from pygame import *

window = display.set_mode((800, 600))
display.set_caption('Пин_Понг')
clock = time.Clock()

back_img = image.load('galaxy.jpg')
background = transform.scale(back_img, (800, 600))

font.init()
fnt = font.Font('ARIAL.TTF', 25)
wl_fnt = font.Font('ARIAL.TTF', 70)
player1_win = wl_fnt.render('Player 1 Win!', True, (255, 255, 255))
player2_win = wl_fnt.render('Player 2 Win!', True, (255, 255, 255))

game = True
finish = False
FPS = 60

class GameSprite(sprite.Sprite):
    def __init__(self, img, width, height, x, y, speed):
        super().__init__()
        self.image = transform.scale(image.load(img), (width, height))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.speed = speed

    def reset(self):
        window.blit(self.image, self.rect)

class Player(GameSprite):
    def __init__(self, img, width, height, x, y, speed):
        super().__init__(img, width, height, x, y, speed)
        self.score = 0

    def update(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < 600 - self.rect.height:
            self.rect.y += self.speed

class Player2(GameSprite):
    def __init__(self, img, width, height, x, y, speed):
        super().__init__(img, width, height, x, y, speed)
        self.score = 0

    def update(self):
        keys = key.get_pressed()
        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_DOWN] and self.rect.y < 600 - self.rect.height:
            self.rect.y += self.speed

class Ball(GameSprite):
    def __init__(self, img, width, height, x, y, speed):
        super().__init__(img, width, height, x, y, speed)
        self.speed_x = speed
        self.speed_y = speed

    def update(self):
        self.rect.x += self.speed_x
        self.rect.y += self.speed_y


        if self.rect.y <= 0 or self.rect.y >= 600 - self.rect.height:
            self.speed_y *= -1


player1 = Player('pin.png', 65 , 100, 20, 300, 10)
player2 = Player2('pin.png', 65 , 100, 725, 300, 10)
ball = Ball('tenis.png', 25, 25, 400, 300, 5)

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        window.blit(background, (0, 0))

        text_score1 = fnt.render(str(player1.score), True, (255, 255, 255))
        text_score2 = fnt.render(str(player2.score), True, (255, 255, 255))
        window.blit(text_score1, (350, 10))
        window.blit(text_score2, (420, 10))


        player1.update()
        player2.update()
        ball.update()

        player1.reset()
        player2.reset()
        ball.reset()


        if sprite.collide_rect(player1, ball) or sprite.collide_rect(player2, ball):

            ball.speed_x *= -1
           

            
        if ball.rect.x < 0:
            player2.score += 1
            ball.rect.x = 400
            ball.rect.y = 300

            ball.speed_x *= -1

        if ball.rect.x > 800 - ball.rect.width:
            player1.score += 1
            ball.rect.x = 400
            ball.rect.y = 300

            ball.speed_x *= -1

  
        if player1.score >= 10 or player2.score >= 10:
            finish = True

    else:
       
        if player1.score >= 10:
            window.blit(player1_win, (250, 250))
        elif player2.score >= 10:
            window.blit(player2_win, (250, 250))

    display.update()
    clock.tick(FPS)