import pygame ,json, pandas as pd
import arabic_reshaper
from bidi.algorithm import get_display


class txet() :

    def __init__(self,Path,Scr):

        self.Scr = Scr.Scr
        self.pl = Scr.pl

        self.Path = Path

        self.font = pygame.font.Font(f"{self.Path}/font/Amiri-Bold.ttf",50)
        self.Words = pd.read_json(f"{self.Path}/font/language/arabic.json")

    #    self.Start_Menu = []
     #   self.Set_Start_Menu()
#
 #       self.Active_list = self.Start_Menu
  #      self.Show_text = True
#
 #       self.Start_game_Menu = []
  #      self.Set_Start_game_Menu()
    

    def Reset(self) :
        self.Active_list = self.Start_Menu
        self.activation(self.Active_list)
    
    def Organize_the_list(self) :
        
        pass
# قائمة اللعبة الرئسية
    def EXISTING(self) :
        
        for W in self.Words[ch] :
            if type(W)  != float:
                w = get_display(arabic_reshaper.reshape(W))
                Word = self.font.render(w,True,"red")
                Word_rect = Word.get_rect(center = (600,position_y))
                self.Start_Menu.append([Word,Word_rect])     
                position_y += 100
    
    

    def Set_Start_game_Menu(self) :
        pass
        ch = ""
        
        
       #  = 100
        for  W in self.Words[ch] :
            if type(W)  != float:
                w = get_display(arabic_reshaper.reshape(W))
                Word = self.font.render(w,True,"red")
                Word_rect = Word.get_rect(center = (-300,position_y))
                self.Start_game_Menu.append([Word,Word_rect])     
                position_y += 100



    def View_Active_list(self) :
        pass
        if self.Show_text :
            for i in self.Active_list :
                self.pl.blit(i[0],i[1])
        


    def Deactivate(self,The_list) :
        position_y = 100
        for l in The_list :
            l[1].center = (-300,position_y)
            position_y += 100
        self.Show_text = False

    def activation(self,The_list) :
        position_y = 100
        for l in The_list :
            l[1].center = (600,position_y)
            position_y += 100
        self.Show_text = True

    def De_Ac_Vi_list(self,Deactivate_list,activation_list,Active_list) : 
        if Deactivate_list :
            self.Deactivate(Deactivate_list)
        if activation_list :
            self.activation(activation_list)
        if Active_list :
            self.Active_list = Active_list