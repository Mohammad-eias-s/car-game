from PIL import Image
import pandas as pd



class game_image () :
    def __init__(self,os):
        self.Path = str(os.getcwd())
        self.bg_name_pic = os.listdir (f"{self.Path}/pictures/Bg_pic/street_1")
        self.cars_name_pic = os.listdir (f"{self.Path}/pictures/All_cars")
        self.pictures_info_for_game = {}
        
    def game_bg_street_1(self) :
        try  :
            pd.read_csv(f"{self.Path}/pictures/All_pic_info/street_1.csv")
        except :
            self.pictures_info_for_game["bg_street_1"] = {"name" : []}
            street_1 = self.pictures_info_for_game["bg_street_1"]
            
            for n in self.bg_name_pic :
                try :
                    bg = Image.open(f"{self.Path}/pictures/Bg_pic/street_1/{n}") 
                    W , H = bg.width,bg.height
                    if W != 1200 or H != 760 :
                        bg.resize((1200,760))
                    street_1["name"].append(n)
                
                        
                except FileNotFoundError :
                    print("l")        
            self.csv_bg_str_1 = pd.DataFrame(self.pictures_info_for_game["bg_street_1"])  
            self.csv_bg_str_1.to_csv(f"{self.Path}/pictures/All_pic_info/street_1", index=False)

    def game_bg_street_2(self) :
        pass       
    def game_cars(self) :     
        self.pictures_info_for_game["cars"] = {"name" : [],
                                               "width" : [],
                                               "height" : []
                                               }
        cars = self.pictures_info_for_game["cars"]
            
        for n in self.cars_name_pic :
            try :
                c_i = Image.open(f"{self.Path}/pictures/All_cars/{n}") 
                W , H = c_i.width,c_i.height
                if W != 60 or H != 100 :
                    resized_c_i = c_i.resize((60,100))
                    resized_c_i.save(f"{self.Path}/pictures/Edits_pic/{n}")
                    """قم بحفظ الصورة المعدلة"""
                else : c_i.save(f"{self.Path}/pictures/Edits_pic/{n}")
                cars["name"].append(n)
                try :
                    cars["width"].append(60)
                    cars["height"].append(100)
                except :
                    cars["width"].append(60)
                    cars["height"].append(100)
            except FileNotFoundError :
                    print("l")        
        self.csv_cars = pd.DataFrame(self.pictures_info_for_game["cars"])  
        self.csv_cars.to_csv(f"{self.Path}/pictures/All_pic_info/cars_info.csv", index=False)


