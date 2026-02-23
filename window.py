import pygame
import time
import pandas as pd

class Screen () :
    """        
                        الوضائف المتوقعة
    
    1                          انشاء نافدة اللعبة و تعين مقاسها
    2       استيراد الصور و الخلفيات و تحويلها و تجهيزها للعرض
    3                                                        ////

    """
    pygame.init()
             
    def __init__(self,Path):
        
        self.Scr = pygame.display
        self.im = pygame.image
        self.Path = Path
        self.Scr.set_caption("لعبة السيارات")
        self.pl = self.Scr.set_mode((1200,760), pygame.FULLSCREEN )
    
        
        self.game_itams = []
#        self.chosses()
        self.bg = []
        self.loud_evre_b_graond()
        self.bg_n = 0
        self.list_car = {}
        self.p = pd.read_csv(f"{self.Path}/pictures/All_pic_info/cars_info.csv")
        self.all_cars()
       
        
    def loud_evre_b_graond(self) :
        S1 = pd.read_csv(f"{self.Path}/pictures/All_pic_info/street_1.csv")
        for s in S1["name"] :   
            self.bg.append(self.im.load(f"{self.Path}/pictures/Bg_pic/street_1/{s}"))
        
    def game_backgraond (self) :
        """تعين الخلفية و تحريكها وعرضها"""
        self.pl.blit(self.bg[self.bg_n],(0,0))
        self.bg_n += 1
        if self.bg_n == 19 : self.bg_n = 0


    def all_cars (self) :
        for n in self.p["name"] :
            car = self.im.load(f"{self.Path}/pictures/Edits_pic/{n}")
            self.list_car[n] = car


    def update(self) :
        """تحديث الشاشة"""
        self.Scr.update()
        
        #background_surface = pygame.transform.scale(background_surface, (SCREEN_WIDTH, SCREEN_HEIGHT))



#    def chosses (self) :
 #       ch_1 = self.im.load(f"{self.Path}/pictures/pic_game/start.png")
  #      self.game_itams.append(ch_1)
   # def ewdf(self) :
    #    self.pl.blit(self.game_itams[0],(400,100))