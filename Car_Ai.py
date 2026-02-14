from PIL import Image
import pandas as pd
import os , random , time
"""التحكم الكامل في اللعبة"""

class Car_Ai () :
    def __init__(self,nem_player,cars):
        self.pd = pd
        self.make_a_map()
        self.one_player_or_two_player(nem_player)
        self.cars = cars
        
    def make_a_map(self) :
        """انشاء خريطة اولية لجميع الاحتمالات"""
        self.demo_map_1 = { 
    #     0,1,2,3,4,5,6,7,8,9      الصفوف  row
    1  : [0,0,0,0,0,0,0,0,0,0] ,
    2  : [0,0,0,0,0,0,0,0,0,0] ,
    3  : [0,0,0,0,0,0,0,0,0,0] ,
    4  : [0,0,0,0,0,0,0,0,0,0] }
        self.demo_map_2 = {
    #     0,1,2,3,4,5,6,7,8,9      الصفوف  row
    5  : [0,0,0,0,0,0,0,0,0,0] ,
    6  : [0,0,0,0,0,0,0,0,0,0] ,
    7  : [0,0,0,0,0,0,0,0,0,0] ,
    8  : [0,0,0,0,0,0,0,0,0,0] 
        }
    
    def one_player_or_two_player(self,nem_player) :
        """صنع خريطة اللعبة علي حسب اختيار اللاعب"""
        if nem_player == 1 :
            self.map_1 , self.map_2 = self.demo_map_1 , self.demo_map_2
        else :  
            self.map_1 = self.demo_map_1                           #{k : v for k , v in self.demo_map.items() if k <= 4 }
    def Ai_for_one_player(self) :
        """الوضيفة الكاملة للتحكم في سيارات اللعبة"""
        space = 0
        car = 1 
        player = 2
        nem_of_cars =  random.randint(0,3)
        self.put_cars(nem_of_cars)
        self.car_moves()

    def rod_is(self,column) :
        """التأكد من عدم اغلاق الطريق علي اللاعب بشكل نهائي"""
        
        place = self.map_1
        
        one_colomen = place[1][0] == 1
        one_col = place[1][1] == 1
        one_co = place[1][2] == 1

        two_colomen = place[2][0] == 1
        two_col = place[2][1] == 1
        two_co = place[2][2] == 1
        
        three_colomen = place[3][0] == 1
        three_col = place[3][1] == 1
        three_co = place[3][2] == 1
        
        four_colomen = place[4][0] == 1
        four_col = place[4][1] == 1
        four_co = place[4][2] == 1
        
        if column == 1:
            if one_colomen == 1:
                return 0
            elif (  two_colomen or two_col ) and (
                    three_colomen or three_col ) and (
                    four_colomen or four_col )   :
                return 0
            else:
                return 1
               
        if column == 2 :
            if two_colomen == 1 :
                return 0
            elif (  one_colomen or one_col ) and (
                    three_colomen or three_col ) and (
                    four_colomen or four_col )   :
                return 0
            else : return 1    
        
        if column == 3 :
            if three_colomen == 1 :
                return 0  
            elif (  one_colomen or one_col ) and (
                    two_colomen or two_col ) and (
                    four_colomen or four_col )   :
                return 0
            
            else : return 1
        
        if column == 4 :
            if four_colomen == 1:
                return 0
            elif (  one_colomen or one_col ) and (
                    two_colomen or two_col ) and (
                    three_colomen or three_col )  :
                return 0
            else:
                return 1
            
    def put_cars(self,nember_of_cars) :
        """وضع السيارات في الخريطة لوضعها في اللعبة"""
        columns = (1,2,3,4)
        place = self.map_1
        if nember_of_cars == 0 :
            None         
        elif nember_of_cars >= 1 :
            column = random.choices(columns,k = nember_of_cars)
            for i in column :
                if self.rod_is(i) == 1 :
                    
                    place[i][0] = 1
                    self.active_car(i)
                    
                else :
                    None
        

    def car_moves(self):
        """تحريك السيارات في الخريطة"""
        columns = (1,2,3,4)
        for i in columns :
            raw = 0
            x = [0]
            
            for n in self.map_1[i] :
                if raw <=  8  :
                    raw += 1
                    x.append(n)
                    
                else :
                    self.map_1[i] = x
                    None    
    def active_car(self,cl) :
        clm = [75,225,375,525]  
        self.cars.comp_car(clm[cl-1])


            
       
       
       
            
       
       
       
       # for bb in b :
        #    if self.demo_map_1[1][0] == 0 or self.demo_map_1[1][1] == 1 :
         #       self.demo_map_1[1][0] = random.choice((0,0,1))
        #
        #    if self.demo_map_1[2][0] == 0 or self.demo_map_1[2][1] == 1 :
          #      self.demo_map_1[2][0] = random.choice((0,0,1))
        #
         #   if self.demo_map_1[3][0] == 0 or self.demo_map_1[3][1] == 1 :
        #        self.demo_map_1[3][0] = random.choice((0,0,1))
      #  
        #    if self.demo_map_1[4][0] == 0 or self.demo_map_1[4][1] == 1 :
      #          self.demo_map_1[4][0] = random.choice((0,0,1))

        
        

        
    


