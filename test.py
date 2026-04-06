from copy import deepcopy as dp
import random as rm
from turtle import Turtle, Screen
import colorgram as clg
import math
import os
from datetime import datetime
import json


class ManageLogs:
    """manage log file and top10 players"""
    def __init__(self):
        self.top10_players = {}
        self.log_files_path = "C:\\Users\\lekha\\OneDrive\\Documents\\python\\100days\\logs"
        self.log_full_path = ""
        self.log_top10_full_path = ""
        self.log_file_top10_name = "top10_players.json"
        self.log_top10_initial_content = {}
        self.update_log_files_full_path()
        self.check_log_file_exists_or_create()
        self.check_log_top10_file_exists_or_create()

    def update_log_files_full_path(self) -> None:
        """generate new file name"""
        self.log_file_name = f"snake_{self.update_date_time()}.json"
        self.log_full_path = os.path.join(self.log_files_path, self.log_file_name)
        self.log_top10_full_path = os.path.join(self.log_files_path, self.log_file_top10_name)

    def check_log_top10_file_exists_or_create(self) -> None:
        """"check if top 10 players fie exists"""
        file_path = self.log_top10_full_path
        if not os.path.isfile(file_path):
            with open(self.log_top10_full_path, "w+") as f:
                print("trying to dump data in the new file")
                json.dump(self.log_top10_initial_content, f, indent = 4)


    def check_log_file_exists_or_create(self):
        """"check if top 10 players fie exists"""
        file_path = self.log_full_path
        if not os.path.isfile(file_path):
            with open(self.log_full_path, 'w+') as f:
                f.write("###beginning of log file")

    def update_top10_list_players(self, plr:str, pnts:int, top:int) -> None:
        """update top list file"""
        with open(self.log_top10_full_path, "r") as f:
            content = json.load(f)
            print("opening file for read")
            print(content)
            content_new = {}
            ind_new = 0
            ind = 0
            content_len = len(content)
            print(content_len)
            new_record_inserted = False
            if len(content) == 0:
                print("creating first record in top 10")
                content_new[str(ind_new)] = {}
                content_new[str(ind_new)]["name"] = plr
                content_new[str(ind_new)]["points"] = pnts
            else:
                while ind_new < top and ind < content_len:
                    print("updating existing top 10 which is not empty already")
                    if content[str(ind)]["points"] < pnts and not new_record_inserted:
                        content_new[str(ind_new)] = {}
                        content_new[str(ind_new + 1)] = {}
                        content_new[str(ind_new + 1)] = {"name":content[str(ind)].get("name"),"points":content[str(ind)].get("points")}
                        content_new[str(ind_new)] = {"name":plr,"points":pnts}
                        ind_new += 2
                        new_record_inserted = True
                    elif content[str(ind)]["points"] == pnts and not new_record_inserted:
                        content_new[str(ind_new)] = {}
                        content_new[str(ind_new + 1)] = {}
                        content_new[str(ind_new)] = {"name":content[str(ind)].get("name"),"points":content[str(ind)].get("points")}
                        content_new[str(ind_new + 1)] = {"name":plr,"points":pnts}
                        ind_new += 2
                        new_record_inserted = True
                    else:
                        content_new[str(ind_new)] = {}
                        content_new[str(ind_new)] = {"name":content[str(ind)].get("name"),"points":content[str(ind)].get("points")}
                        ind_new += 1
                    ind += 1
            print(content_new)
        with open(self.log_top10_full_path, "w") as f:
            print("saving top 10 data to file")
            json.dump(dict(content_new), f, indent = 4)

    def update_log_file(self, plr:str) -> None:
        """create new log file"""
        return None

    def read_log_top10_file(self) -> None:
        """create new log file"""
        return None

    def update_date_time(self) -> str:
        """calculate datetime for new game"""
        now_date_time = datetime.now()
        log_name = str(now_date_time.strftime("%Y%m%d%H%M%S"))
        return log_name

class Snake:
    """manage snake"""
    def __init__(self, x_scr_lim, y_scr_lim, dot_sz, snk_len):
        self.snake = []
        self.snake_initial_length = snk_len
        self.snake_len = snk_len
        self.x_scr_lim = x_scr_lim
        self.y_scr_lim = y_scr_lim
        self.continue_moving = True
        self.dot_size = dot_sz
        self.snake_init_head_coord = 0
        self.initial_position = []
        self.update_calc_snake_init_position()
        self.create_snake_main()

    def update_snake_turn_left(self):
        """turn turtle left"""
        self.snake[0].setheading(self.snake[0].heading() + 90)

    def update_snake_turn_right(self):
        """turn turtle right"""
        self.snake[0].setheading(self.snake[0].heading() - 90)

    def update_continue_moving(self) -> None:
        """update continue moving to true"""
        self.continue_moving = True

    def create_snake_main(self):
        """create main turtle"""
        for _ in range(self.snake_initial_length):
            turt = Turtle(shape = 'square')
            turt.penup()
            turt.color("white")
            turt.setposition(self.initial_position[_])
            self.snake.append(turt)
        return self.snake

    def update_snake_increase(self) -> None:
        """update main turtle"""
        self.snake_len += 1
        self.snake.append(Turtle(shape="square"))
        self.snake[self.snake_len - 1].penup()
        self.snake[self.snake_len - 1].color("white")

    def check_snake_outside_screen(self) -> bool:
        """check if turtle is inside the screen"""
        if (abs(int(self.snake[0].xcor())) >= abs(int(self.x_scr_lim/2) - self.dot_size)
            or abs(int(self.snake[0].ycor())) >= abs(int(self.y_scr_lim/2) - self.dot_size)):
            print("outside the screen")
            return True
        return False

    def check_snake_eat_dot(self,x_coord:int, y_coord:int) -> bool:
        """check if dot was eaten"""
        if ((x_coord - self.dot_size/2 <= int(self.snake[0].xcor()) <= x_coord + self.dot_size/2)
            and (y_coord - self.dot_size/2 <= int(self.snake[0].ycor()) <= y_coord + self.dot_size/2)):
            return True
        return False

    def move_snake_body(self) -> None:
        """body catch up with a head"""
        for i in reversed(range(1, self.snake_len)):
            self.snake[i].setposition(self.snake[i - 1].position())

    def move_snake_head(self) -> None:
        """move snake head"""
        self.snake[0].forward(20)

    def check_snake_eat_tale(self) -> bool:
        """check if snake eats it's tale"""
        for i in reversed(range(1, self.snake_len)):
            if self.snake[0].position() == self.snake[i].position():
                self.continue_moving = False
                print("eaten its tail")
                return True
        return False

    def update_calc_snake_init_position(self) -> None:
        """calculate snake initial position for to (re)start"""
        init_pos = self.snake_init_head_coord
        for _ in range(self.snake_initial_length):
            self.initial_position.append((init_pos, 0))
            init_pos -= self.dot_size
        print(self.initial_position)

    def update_reset_snake(self) -> None:
        """restart the game"""
        i = self.snake_initial_length
        while i < self.snake_len:
            self.snake[i].teleport(1000, 1000)
            self.snake.pop(i)
            self.snake_len -= 1
        for _ in range(self.snake_len):
            self.snake[_].setposition(self.initial_position[_])
        self.continue_moving = False

class Food:
    """manage snake food"""
    def __init__(self, dot_sz:int):
        self.food = []
        self.dot_sz = dot_sz
        self.dot_nb = 0
        self.coord = []
        self.create_snake_food()

    def create_snake_food(self) -> None:
        """create food turtle"""
        self.create_new_food_coordinates()
        self.hide_snake_food()
        trtl = Turtle()
        trtl.hideturtle()
        trtl.shape('circle')
        trtl.color("white")
        trtl.teleport(self.coord[0], self.coord[1])
        trtl.dot(self.dot_sz,"white")
        trtl.showturtle()
        self.food.append(trtl)
        self.dot_nb += 1

    def hide_snake_food(self) -> None:
        """hide previous food"""
        if self.dot_nb > 0:
            self.food[self.dot_nb - 1].hideturtle()
            self.food[self.dot_nb - 1].clear()

    def create_new_food_coordinates(self) -> list:
        """new coordinates for food"""
        self.coord.clear()
        self.coord.append(rm.randint(-250, 250))
        self.coord.append(rm.randint(-250, 250))

class Scoreboard:
    """manage scoreboard"""
    def __init__(self, x_scr_lim, y_scr_lim):
        self.score = 0
        self.initial_x = 0
        self.x_scr_lim = x_scr_lim
        self.y_scr_lim = y_scr_lim
        self.update_x_coord_score()
        self.score_trtl = self.create_snake_score()


    def create_snake_score(self) -> None:
        """generate score turtle"""
        score_trtl = Turtle()
        score_trtl.hideturtle()
        score_trtl.color("white", "white")
        score_trtl.shape("square")
        score_trtl.shapesize(stretch_wid=0.01, stretch_len=0.01, outline=1)
        score_trtl.penup()
        score_trtl.teleport(self.initial_x, self.y_scr_lim/2 - 30)
        score_trtl.showturtle()
        score_trtl.write("Your current score: 0", font=("Arial", 16, "bold"))
        return score_trtl

    def update_x_coord_score(self) -> None:
        """where to display the score"""
        x_coord = self.x_scr_lim/8
        x_coord = (-1) * self.x_scr_lim/2 + x_coord
        self.initial_x = x_coord

    def update_snake_score(self) -> None:
        """update score"""
        self.score += 1
        self.score_trtl.clear()
        self.score_trtl.write(f"Your score is: {self.score}", font=("Arial", 16, "bold"))

    def update_reset_score(self) -> None:
        """reset the score"""
        self.score = 0
        self.score_trtl.clear()
        self.score_trtl.write(f"Your score is: {self.score}", font=("Arial", 16, "bold"))

    def read_score(self) -> int:
        """get current score"""
        return self.score
