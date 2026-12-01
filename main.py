import pygame
import random

class Longevity:
    def __init__(self):
        pygame.init()

        self.speed = 5
        
        self.load_images()
        self.new_game()
        
        self.init_fallers()

        self.to_right = False
        self.to_left = False

        self.clock = pygame.time.Clock()

        self.w_width, self.w_height = 640, 480

        self.window = pygame.display.set_mode((640,480))

        self.robot_xy = [(self.w_width / 2) - (self.robot.get_width() / 2), self.w_height - self.robot.get_height()]

        
        
        pygame.display.set_caption("Longevity")

        self.game_font = pygame.font.SysFont("Arial", 17)
        self.main_loop()

    def load_images(self):
        self.coin = pygame.image.load("coin.png")
        self.monster = pygame.image.load("monster.png")
        self.robot = pygame.image.load("robot.png")

    def new_game(self):
        self.health = 25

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

    # def robot_overlap(self, something):
    #     # something = [x1, y1, x2, y2, show]
    #     pass

    def _rand_coord(self):
        max_w = max(self.coin.get_width(), self.monster.get_width())
        return [random.randint(0, 640 - max_w), random.randint(-480, 0)]
    
    def init_fallers(self):

        good_stuff = ["Workout Session", "Long run", "Blueberries", "Salmon", "8hr sleep"]

        bad_stuff = ["All-nighter", "Drugs", "French Fries", "Sugar Drinks", "Binge-drinking"]

        # # image, name, good / bad, image coordinates, text coordinates
        # good_fallers = [[self.coin, random.choice(good_stuff), True, self._rand_coord()] for i in range(5)]
        # bad_fallers = [[self.monster, random.choice(bad_stuff), False, self._rand_coord()] for i in range(5)]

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




    # def move(self, move_y, move_x):

    #     if self.game_solved():
    #         return

    #     robot_old_y, robot_old_x = self.find_robot() 
    #     robot_new_y = robot_old_y + move_y
    #     robot_new_x = robot_old_x + move_x

    #     if self.map[robot_new_y][robot_new_x] == 1:
    #         return

    #     if self.map[robot_new_y][robot_new_x] in [3, 5]:
    #         box_new_y = robot_new_y + move_y
    #         box_new_x = robot_new_x + move_x

    #         if self.map[box_new_y][box_new_x] in [1, 3, 5]:
    #             return

    #         self.map[robot_new_y][robot_new_x] -= 3
    #         self.map[box_new_y][box_new_x] += 3

    #     self.map[robot_old_y][robot_old_x] -= 4
    #     self.map[robot_new_y][robot_new_x] += 4
    #     self.moves += 1

    # def find_robot(self):
    #     for y in range(self.height):
    #         for x in range(self.width):
    #             if self.map[y][x] in [4, 6]:
    #                 return (y, x)

    def draw_window(self):
        self.window.fill((50,50,50))
        self.window.blit(self.robot, tuple(self.robot_xy))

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
            
        game_text = self.game_font.render("HP: " + str(self.health), True, (255, 255, 255))
        self.window.blit(game_text, (0, 0))
        
        pygame.display.flip()



        # if self.game_solved():
        #     game_text = self.game_font.render("Congratulations, you solved the game!", True, (255, 0, 0))
        #     game_text_x = self.scale * self.width / 2 - game_text.get_width() / 2
        #     game_text_y = self.scale * self.height / 2 - game_text.get_height() / 2
        #     pygame.draw.rect(self.window, (0, 0, 0), (game_text_x, game_text_y, game_text.get_width(), game_text.get_height()))
        #     self.window.blit(game_text, (game_text_x, game_text_y))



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
        

    def game_solved(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.map[y][x] in [2, 6]:
                    return False
        return True

if __name__ == "__main__":
    Longevity()