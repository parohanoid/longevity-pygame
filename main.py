import pygame
import random

class Longevity:
    def __init__(self):
        pygame.init()

        self.speed = 5
        
        self.load_images()
        self.new_game()
        
        pygame.display.set_caption("Longevity")

        self.game_font = pygame.font.SysFont("Arial", 17)
        self.main_loop()

    def load_images(self):
        self.coin = pygame.image.load("coin.png")
        self.monster = pygame.image.load("monster.png")
        self.robot = pygame.image.load("robot.png")

    def new_game(self):
        self.health = 25
        self.init_fallers()

        self.to_right = False
        self.to_left = False

        self.clock = pygame.time.Clock()

        self.w_width, self.w_height = 640, 480

        self.window = pygame.display.set_mode((640,480))

        self.robot_xy = [(self.w_width / 2) - (self.robot.get_width() / 2), self.w_height - self.robot.get_height()]

    def main_loop(self):
        while True:
            self.check_events()
            self.draw_window()
            
            if self.to_right:
                self.robot_xy[0] += (self.speed * 1.4)
            if self.to_left:
                self.robot_xy[0] -= (self.speed * 1.4)

            self.clock.tick(60)
            
    def check_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    self.to_left = True
                if event.key == pygame.K_RIGHT:
                    self.to_right = True
                if event.key == pygame.K_F2:
                    self.new_game()
                if event.key == pygame.K_ESCAPE:
                    exit()
    
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT:
                    self.to_left = False
                if event.key == pygame.K_RIGHT:
                    self.to_right = False

            if event.type == pygame.QUIT:
                exit()


    def _rand_coord(self):
        max_w = max(self.coin.get_width(), self.monster.get_width())
        return [random.randint(0, 640 - max_w), random.randint(-480, 0)]
    
    def init_fallers(self):

        good_stuff = ["Workout Session", "Long run", "Healthy Food", "Vitamins", "Consistent sleep"]

        bad_stuff = ["All-nighter", "Drugs", "Fast Food", "Sugary Drinks", "Binge-drinking"]

        # faller state in this order in a list
        # image, name, good / bad, image coordinates, text coordinates

        self.fallers = []

        for i in range(10):
            coords = self._rand_coord()
            if i < 5:
                self.fallers.append([self.coin, random.choice(good_stuff), True, coords, [coords[0], coords[1] - 27]]) # text above the coin
            else:
                self.fallers.append([self.monster, random.choice(bad_stuff), False, coords, [coords[0], coords[1] - 43]]) # text above the monster

    def respawn(self, faller):
        coords = self._rand_coord()
        faller[3] = coords
        faller[4] = [coords[0], coords[1] - (27 if faller[2] else 43)]


    def draw_window(self):
        self.window.fill((50,50,50))
        self.window.blit(self.robot, tuple(self.robot_xy))

        result = self.game_won()
        if result is None:
            for faller in self.fallers:
                self.window.blit(faller[0], faller[3])
                
                game_text = self.game_font.render(faller[1], True, (255, 255, 255))
                self.window.blit(game_text, faller[4])

                faller[3][1] += self.speed
                faller[4][1] += self.speed

                if (faller[3][1] + (20 if faller[2] else 35)) >= 480:
                    self.respawn(faller)

                if self.check_collision(faller):
                    self.respawn(faller)
        elif result == True:
            game_text = self.game_font.render("Congratulations, You Won! Good Habits! :)", True, (0, 255, 0))
            game_text_x = (self.w_width / 2) - (game_text.get_width() / 2)
            game_text_y = (self.w_height / 2) - (game_text.get_height() / 2)
            pygame.draw.rect(self.window, (0, 0, 0), (game_text_x, game_text_y, game_text.get_width(), game_text.get_height()))
            self.window.blit(game_text, (game_text_x, game_text_y))
        elif result == False:
            game_text = self.game_font.render("Sorry, You Lost, Bad Habits :(", True, (255, 0, 0))
            game_text_x = (self.w_width / 2) - (game_text.get_width() / 2)
            game_text_y = (self.w_height / 2) - (game_text.get_height() / 2)
            pygame.draw.rect(self.window, (0, 0, 0), (game_text_x, game_text_y, game_text.get_width(), game_text.get_height()))
            self.window.blit(game_text, (game_text_x, game_text_y))
            
        game_text = self.game_font.render("HP: " + str(self.health), True, (255, 255, 255))
        self.window.blit(game_text, (0, 0))

        game_text = self.game_font.render("F2 = new game", True, (255, 255, 255))
        self.window.blit(game_text, (200, 10))

        game_text = self.game_font.render("Esc = exit game", True, (255, 255, 255))
        self.window.blit(game_text, (400, 10))
        
        pygame.display.flip()



    def check_collision(self, faller):

        faller_x_bounds = [faller[3][0], faller[3][0] + faller[0].get_width()]
        faller_bottom = faller[3][1] + faller[0].get_height()

        
        robot_x_bounds = [self.robot_xy[0], self.robot_xy[0] + self.robot.get_width()]
        robot_top = self.robot_xy[1]

        if robot_x_bounds[0] <= faller_x_bounds[1] and robot_x_bounds[1] >= faller_x_bounds[0] and faller_bottom >= robot_top:

            if faller[2]:
                self.health += 1
            else:
                self.health -= 1

            return True

        return False
        

    def game_won(self):
        if self.health >= 50:
            return True
        elif self.health <= 0:
            return False
        else:
            return None


if __name__ == "__main__":
    Longevity()