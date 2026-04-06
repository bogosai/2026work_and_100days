"""classes for game"""

# from copy import deepcopy as dp
import random as rm
from turtle import Turtle
import time as t
# import colorgram as clg
# import math
import os


class Player(Turtle):
    """player classblueprint"""
    def __init__(self, plr_seg:int, dot_sz:int, scr_hei:int, scr_wid:int):
        super().__init__()
        self.player = []
        self.player_segments = plr_seg
        self.dot_size = dot_sz
        self.screen_heigth = scr_hei
        self.screen_width = scr_wid
        self.y_limit = 0
        self.center_limit = dot_sz
        self.back_limit = 0
        self.color("white")
        self.side = "left"
        self.hit = False
        self.hits = 0
        self.initial_positions = []
        self.headg = 0
        self.update_limits()

    def update_limits(self) -> None:
        """limit player movements"""
        self.y_limit = int(self.screen_heigth/2) - self.dot_size
        self.back_limit = int(self.screen_width/2) - self.dot_size

    def look_up(self) -> None:
        """move player up"""
        self.player[0].setheading(90)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()

    def look_down(self) -> None:
        """move player down"""
        self.player[0].setheading(270)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()

    def look_forward(self) -> None:
        """move player forward"""
        self.player[0].setheading(0)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()

    def look_backwards(self) -> None:
        """move player backwards"""
        self.player[0].setheading(180)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()

    def look_45(self) -> None:
        """move 45"""
        self.player[0].setheading(45)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()

    def look_135(self) -> None:
        """move 45"""
        self.player[0].setheading(135)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()

    def look_225(self) -> None:
        """move 45"""
        self.player[0].setheading(225)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()

    def look_315(self) -> None:
        """move 45"""
        self.player[0].setheading(315)
        if self.check_not_reached_screen_limits():
            self.player[0].forward(10)
            self.update_align_body_with_head()


    def update_align_body_with_head(self) -> None:
        """align body with head"""
        xcor = self.player[0].xcor()
        ycor = self.player[0].ycor()
        for _ in self.player[1:]:
            ycor -= 20
            _.setposition(xcor, ycor)

    def update_player_hit(self) -> None:
        """update hit statistics and stop player from hitting"""
        self.hits += 1
        self.hit = True
        if self.side == "left":
            for _ in self.player:
                _.setheading(0)
        else:
            for _ in self.player:
                _.setheading(180)

    def remove_player_hit(self) -> None:
        """allow user to hit"""
        self.hit = False

    def check_not_reached_screen_limits(self) -> bool:
        """check if player reached the screen limit to stop it from moving"""
        heading = self.player[0].heading()
        for _ in self.player:
            if heading in (45, 90, 135) and _.ycor() >= self.y_limit:
                return False
            elif heading in (225, 270, 315) and _.ycor() <= (-1) * self.y_limit:
                return False
            if self.side == "left":
                if heading in (0, 45, 315) and  self.center_limit >= abs(_.xcor()):
                    return False
                elif heading in (135, 180, 225) and abs(_.xcor()) >= abs(self.back_limit):
                    return False
            else:
                if heading in (0, 45, 315) and abs(self.back_limit) <= abs(_.xcor()):
                    return False
                elif heading in (135, 180, 225) and abs(_.xcor()) <= self.center_limit:
                    return False
        return True

    def create_player(self) -> None:
        """generate player"""
        for _ in range(self.player_segments):
            trtl = Turtle(shape="square")
            trtl.color("white")
            trtl.penup()
            trtl.goto(self.initial_positions[_][0], self.initial_positions[_][1])
            trtl.setheading(self.headg)
            self.player.append(trtl)

    def update_restore_initial_pos(self) -> None:
        """generate player"""
        for _ in range(self.player_segments):
            self.player[_].goto(self.initial_positions[_][0], self.initial_positions[_][1])
            self.player[_].setheading(self.headg)

    def update_calc_initial_player_coord(self) -> None:
        """calculate initial coordinates of the player"""
        x_pos = 0
        y_pos = 0
        if self.side == "left":
            x_pos = int(self.screen_width/2) + int(self.dot_size)
        else:
            x_pos = int(self.screen_width/2) + int(self.dot_size)
        y_pos = int(round(self.player_segments/2)) * self.dot_size - int(self.dot_size/2)
        for _ in range(self.player_segments):
            if _ != 0:
                y_pos -= self.dot_size
            if self.side == "left":
                x_pos = (-1) * (int(self.screen_width/2) - int(self.dot_size))
            else:
                x_pos = int(self.screen_width/2) - int(self.dot_size)
            self.initial_positions.append((x_pos, y_pos))
        print(self.initial_positions)

class Player1(Player):
    """manage player 1"""
    def __init__(self, plr_seg:int, dot_sz:int, scr_hei:int, scr_wid:int):
        super().__init__(plr_seg, dot_sz, scr_hei, scr_wid)
        self.side = "left"
        self.headg = 0
        self.update_calc_initial_player_coord()
        self.create_player()
        

class Player2(Player):
    """manage player 1"""
    def __init__(self, plr_seg:int, dot_sz:int, scr_hei:int, scr_wid:int):
        super().__init__(plr_seg, dot_sz, scr_hei, scr_wid)
        self.side = "right"
        self.headg = 180
        self.update_calc_initial_player_coord()
        self.create_player()

class PlayerScore(Turtle):
    """template for generic player score"""
    def __init__(self, scr_hei:int):
        super().__init__()
        self.y_cor = int(scr_hei/2) - 40
        self.score = 0
        self.color("white")
        self.penup()
        self.hideturtle()

    def update_score(self) -> None:
        """update score for a player"""
        self.score += 1
        self.clear()
        self.write(f"SCORE: {self.score}", font=("Arial", 12, "bold"))

class Player1Score(PlayerScore):
    """manage player 1 score"""
    def __init__(self, scr_hei:int, scr_wid:int):
        super().__init__(scr_hei)
        self.x_cor = (-1) * int(scr_wid/7)
        self.goto(self.x_cor, self.y_cor)
        self.write(f"SCORE: {self.score}", font=("Arial", 12, "bold"))

class Player2Score(PlayerScore):
    """manage player 2 score"""
    def __init__(self, scr_hei:int, scr_wid:int):
        super().__init__(scr_hei)
        self.x_cor = 40
        self.goto(self.x_cor, self.y_cor)
        self.write(f"SCORE: {self.score}", font=("Arial", 12, "bold"))

class Ball(Turtle):
    """manage ball"""
    def __init__(self, dot_sz:int, scr_hei:int, scr_wid:int):
        super().__init__()
        self.screen_heigth = scr_hei
        self.screen_width = scr_wid
        self.dot_size = dot_sz
        self.shape("circle")
        self.color("white")
        self.penup()
        self.speed(10)
        self.continue_moving = True
        self.y_limit = 0
        self.back_limit = 0
        self.update_limits()

    def update_limits(self) -> None:
        """limit player movements"""
        self.y_limit = int(self.screen_heigth/2) - self.dot_size
        self.back_limit = int(self.screen_width/2)

    def move_the_ball(self, ) -> None:
        """move the ball in set direction"""
        self.forward(10)

    def check_goal(self) -> bool:
        """check if hits the wall"""
        coord = abs(self.xcor())
        if abs(self.screen_width/2) <= coord:
            print("goal!")
            os.system("cls")
            # self.continue_moving = False
            self.goto(0, 0)
            return True
        return False

    def check_bottom_flor_contact(self) -> bool:
        """check if bottom flow ctouched"""
        if self.ycor() > 0 and self.ycor() >= self.y_limit:
            return True
        elif self.ycor() < 0 and self.ycor() <= (-1) * self.y_limit:
            return True
        return False

    def update_rebound_from_top_bottom(self) -> None:
        """check the angle of reflection from top or bottom"""
        heading = self.heading()
        if 0 < heading <= 90 or 180 < heading <= 270:
            angle = heading - (180 - 180 - heading * 2)
            self.setheading(angle)
        else:
            angle = heading + (180 - 180 - heading * 2)
            self.setheading(angle)

    # def calc_player_upper():
    # def calc_player_center():
    # def calc_player_center():

    def update_angle_on_player_rebound(self, pl_angl:float, pl_spd:int, pl_hit_seg:int, pl_segs:int, pl_side:str) -> None:
        """rebound from player"""
        # pl_heading = pl_angl
        # pl_middle = pl_segs/2
        # ### left same direction
        # if pl_side == "left" and 180 < pl_heading < 360 and 180 < self.heading() < 360:
        #     print("left down")
        #     angle = self.heading() - (180 - 180 - self.heading() * 2) - 10
        #     self.setheading(angle)
        # elif pl_side == "left" and 0 < pl_heading < 180 and 0 < self.heading() < 180:
        #     print("left up")
        #     angle = self.heading() + (180 - 180 - self.heading() * 2) + 10
        #     self.setheading(angle)
        # ### left just palo
        # if pl_side == "left" and 180 < pl_heading < 360:
        #     print("left down")
        #     angle = self.heading() - (180 - 180 - self.heading() * 2)
        #     self.setheading(angle)
        # elif pl_side == "left" and 0 < pl_heading < 180:
        #     print("left up")
        #     angle = self.heading() + (180 - 180 - self.heading() * 2)
        #     self.setheading(angle)
        # ### right same direction
        # elif pl_side == "right" and 180 < pl_heading < 360 and 180 < self.heading() < 360:
        #     print("right down")
        #     angle = self.heading() + (180 - 180 - self.heading() * 2) + 10
        #     self.setheading(angle)
        # elif  pl_side == "right" and 0 < pl_heading < 180 and 0 < self.heading() < 180:
        #     print("right up")
        #     angle = self.heading() - (180 - 180 - self.heading() * 2) - 10
        #     self.setheading(angle)
        # ### right just palo
        # elif pl_side == "right" and 180 < pl_heading < 360:
        #     print("right down")
        #     angle = self.heading() + (180 - 180 - self.heading() * 2)
        #     self.setheading(angle)
        # elif  pl_side == "right" and 0 < pl_heading < 180:
        #     print("right up")
        #     angle = self.heading() - (180 - 180 - self.heading() * 2)
        #     self.setheading(angle)
        # else:
        #     print("reound 180/0")
        #     angle = self.heading() + 180
        #     self.setheading(angle)
        print("reound 180/0")
        angle = self.heading() + 180
        self.setheading(angle)
        

