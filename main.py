from window import Screen
from image import game_image
#from Car_Ai import Car_Ai
from car_Ai_from_google import Car_Ai
from cars import Cars
import pygame , pandas , os
from sys import exit
from Text import txet
#---------------------
Path = os.getcwd()   # 
#---------------------

Scr = Screen(Path)
Game_image = game_image(os)
Tx = txet(Path,Scr)
#----------------
clock = pygame.time.Clock()

print(Scr.list_car)

pygame.init()

car = Cars(Path,Scr,0)
car_2 = Cars(Path,Scr,1)
players = []




def GAME(player_nem) :
    global players
    c_a = Car_Ai(player_nem,car,car_2)
    raning = True
    e = 0
    
    while raning :
        for event in pygame.event.get() :
            if event.type == pygame.QUIT :
                pygame.quit()
                exit()
        keys = pygame.key.get_pressed()      
        for player in players :
            player.control(keys)
    
     
        Scr.game_backgraond()
        if e == 25 :
            os.system("cls" if os.name == "nt" else "clear")
            c_a.Ai_for_one_player()
            print(pandas.DataFrame(c_a.map_1))
            e = 0
        for player in players :
            player.View_active_player_car()
            player.Show_Active_Computer_Car()
    
        if player_nem == 2 :
            if car.collide_computer_car() or car_2.collide_computer_car() :
                Tx.Reset()
                c_a.Reset()
                car.Reset()
                car_2.Reset() 
                raning = False
                players = []
        else :
            if car.collide_computer_car() :
                Tx.Reset()
                c_a.Reset()
                car.Reset()
                raning = False
                players = []
        e += 1

        clock.tick(30)
        Scr.update()
        
               
 
                
def User_interfac() :
    Start_M = False
    Start_game_M = False
    while True :
        Scr.game_backgraond()
        for event in pygame.event.get() :
            
            if event.type == pygame.QUIT :
                pygame.quit()
                exit()

            if event.type == pygame.MOUSEBUTTONUP :

                if Tx.Start_Menu[0][1].collidepoint(event.pos) :
                    Start_M = True
                    Tx.De_Ac_Vi_list(Tx.Active_list,Tx.Start_game_Menu,Tx.Start_game_Menu)
                    
                
                elif Tx.Start_Menu[-1][1].collidepoint(event.pos) :
                    
                    pygame.quit()
                    exit()
                elif Start_M :
                    if Tx.Start_game_Menu[0][1].collidepoint(event.pos) :
                        players.append(car) 
                        car.View_player_cars_list = True
                        car.Number_of_active_player = 1
                        Tx.Deactivate(Tx.Active_list)
                        Start_game_M = "player"
                    
                    elif Tx.Start_game_Menu[1][1].collidepoint(event.pos) :
                        
                        car.View_player_cars_list = True
                        car_2.View_player_cars_list = True
                        car.Set_list_cars()
                        car_2.Set_list_cars()
                        
                        car.Number_of_active_player = 2
                        
                        Tx.Deactivate(Tx.Active_list)
                        Start_game_M = "Two_player"
                        players.append(car) 
                        players.append(car_2) 
                if Start_game_M == "player" :
                    
                    car.Set_list_cars()
                    car.chosse_player_car(event)
                    
                    Tx.Deactivate(Tx.Active_list)        
                            
                    if car.player_choose_car :
                        GAME(1)
                            
                        Start_M = False
                        Start_game_M = False
                
                elif Start_game_M == "Two_player" :
                    
                    car.chosse_player_car(event)
                    car_2.chosse_player_car(event)
                    
                    Tx.Deactivate(Tx.Active_list)        
                            
                    if car.player_choose_car and car_2.player_choose_car :
                        
                        GAME(2)
                    
                        Start_M = False
                        Start_game_M = False
                
        car.View_player_cars_list_on_screen()
        car_2.View_player_cars_list_on_screen()

        Tx.View_Active_list()
        clock.tick(20)
        Scr.update()
