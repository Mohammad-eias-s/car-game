import pygame
import random , math ,ast
import pandas as pd
class Cars() :
    CONTROLS = {
        0 : {
          "UP" : pygame.K_w ,
          "DOWN" :pygame.K_s,
          "LEFT" :pygame.K_a,
          "RIGHT" :pygame.K_d
       },
        1 : {
          "UP" : pygame.K_UP ,
          "DOWN" :pygame.K_DOWN,
          "LEFT" :pygame.K_LEFT,
          "RIGHT" :pygame.K_RIGHT }
    }
    START_PLACE = {
        0 :(300,500),
        1 :(900,500)
    }
    LIMT_MOVE = {
        0 : (20,510),
        1 : (620,1120)
    }
    Players_list_cars = []
    View_Active_Player = []

    def __init__(self,Path,Scr,player_num):
        #
        self.Path = Path
        self.player_number = player_num
        self.Number_of_active_player = 0
        #
        self.Scr = Scr.Scr
        self.pl = Scr.pl
        self.list_car = Scr.list_car
        self.game_size = self.Scr.get_window_size()
        #
        self.player_controls = self.CONTROLS.get(self.player_number)
        self.limt = self.LIMT_MOVE.get(self.player_number)
        self.player_start_place = self.START_PLACE.get(self.player_number)
        #
        self.read_car_info()
        self.list_keys = self.list_car.keys()
        #
        self.player_list_cars = {}
        self.View_player_cars_list = False
        self.player_choose_car = ()
        #
        self.computer_active_list_cars = [] 

#====================================================

    def Reset(self):
        """اعادة تعين في حالة البدأ من جديد"""
        self.computer_active_list_cars = []
        self.player_choose_car = ()
        self.Set_list_cars()

#===========================================================

    def Set_list_cars (self) :
        """تجهيز قائمة تعرض السيارات التي سيختار منها اللاعبين"""
        if self.Number_of_active_player == 1 :
            game_x = self.game_size[0]
            self.moor_x = 30
            self.moor_y = 40
        
        else :
            game_x = self.game_size[0] // 2
            if self.player_number == 1 :
                self.moor_x  = game_x + 30
                self.moor_y  = 40
            else :
                self.moor_x = 30
                self.moor_y = 40

        Margin = 20
        car_width = self.width_info 
        car_height = self.height_info
        number_of_cars = self.nember_of_cars
        game_x = self.game_size[0]
        game_y = self.game_size[1]
        cols = (game_x - Margin) // (car_width[0] + Margin)
        
        if cols == 0 :
            cols = 1

        rows = math.ceil(number_of_cars / cols)


        for i, car_key in zip(range(number_of_cars), self.list_keys):
            current_col = i % cols
            current_row = i // cols
            x = Margin + current_col * (car_width[number_of_cars-1] + Margin)
            y = Margin + current_row * (car_height[number_of_cars-1] + Margin)
            self.player_list_cars[car_key]= self.list_car[car_key],self.list_car[car_key].get_rect(center = (x+self.moor_x,y+self.moor_y))
        self.Players_list_cars.append(self.player_list_cars)
        
                                
    def View_player_cars_list_on_screen (self):
            """تقوم بعرض قائمة السيارات المتوفرة علي الشاشة للاعبان"""
            if self.View_player_cars_list == True :
                for car_key in self.Players_list_cars[self.player_number] :
                    self.pl.blit(self.Players_list_cars[self.player_number][car_key][0],self.Players_list_cars[self.player_number][car_key][1])

#--------------------------------------------------------------------------------------

    def chosse_player_car(self,event) :
        """الوظيفة التي تتحقق من السيارة التي اختارها اللاعب ليلعب فيها"""
        for player_name_car in self.player_list_cars :
            if  self.player_list_cars[player_name_car][1].collidepoint(event.pos) :
                self.player_choose_car = player_name_car
                self.Set_player_car()
                self.View_player_cars_list = False

    def Set_player_car(self) :
        """تعين موضع سيارة اللاعب و مربع التحكم"""
        self.player_car_rect = self.player_list_cars[self.player_choose_car][1]
        self.player_car_rect.center = self.player_start_place
        self.View_Active_Player.append([self.player_list_cars[self.player_choose_car][0],self.player_car_rect])
    def View_active_player_car(self) :
        """عرض سيارة اللاعب خلال اللعبة"""
        #for i in self.View_Active_Player :
        self.pl.blit(self.player_list_cars[self.player_choose_car][0],self.player_list_cars[self.player_choose_car][1])
    
    

#===========================================

#===========================================

    def read_car_info(self) :
        self.info_car = pd.read_csv(f"{self.Path}/pictures/All_pic_info/cars_info.csv")
        self.info_car_name = self.info_car["name"]
        self.nember_of_cars = len(self.info_car_name)
        self.width_info = self.info_car["width"].to_list()
        self.height_info = self.info_car["height"].to_list()
        
    
        
#==========================================

    def Set_computer_cars(self,position) :
        """تجهيز العوائق من السيارات لوضعها في اللعبة"""
        self.chosse = random.choice(self.info_car_name)
        self.computer_active_list_cars.append([self.list_car[self.chosse],self.list_car[self.chosse].get_rect(center = (position,-60))])
                
    def collide_computer_car(self):
        """تتحقق من اذا ما كان اللاعب اصطدم بي احد العوائق من السيارات"""
        for computer_car in self.computer_active_list_cars:
            if self.player_car_rect.colliderect(computer_car[1]) :
                return True

    def Deactivate_computer_car(self):
        """إنشاء قائمة جديدة تحتوي على السيارات التي لم تصل إلى نقطة الإلغاء"""
        self.computer_active_list_cars = [car for car in self.computer_active_list_cars if car[1].y < 761]

    def  Show_Active_Computer_Car(self) :
        """تعرض عوائق السيارت علي الشاشة في اللعبة"""
        for computer_car in self.computer_active_list_cars :
            self.pl.blit(computer_car[0],computer_car[1])
            computer_car[1].y += 6
        self.Deactivate_computer_car()

#======================================

    def control(self,keys) :
        """تتحكم في سيارات اللاعبين"""
        
        if keys[self.player_controls["UP"]] : 
            if self.player_car_rect.y >= 400 : self.player_car_rect.y -= 6
         
        if keys[self.player_controls['DOWN']] : 
            if self.player_car_rect.y <= 650 : self.player_car_rect.y += 8
        
        if keys[self.player_controls['LEFT']] :
            if self.player_car_rect.x >= self.limt[0] : self.player_car_rect.x -= 11
        if keys[self.player_controls['RIGHT']] : 
            if self.player_car_rect.x <= self.limt[1] : self.player_car_rect.x += 11