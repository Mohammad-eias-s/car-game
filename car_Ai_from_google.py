from PIL import Image
import pandas as pd
import os, random, time
from collections import deque

"""التحكم الكامل في اللعبة"""

class Car_Ai () :
    def __init__(self,nem_player,player_1,player_2):
        self.pd = pd
        self.make_a_map()
        self.nem_player = nem_player
        self.one_player_or_two_player(nem_player)
        self.cars = player_1
        self.cars_2 = player_2
    
    def Reset(self) :
        if self.nem_player == 1 :
            self.map_1 , self.map_2 = self.demo_map_1 , self.demo_map_2
        else :  
            self.map_1 = self.demo_map_1

    def make_a_map(self) :
        """انشاء خريطة اولية لجميع الاحتمالات"""
        # الخريطة: المفاتيح هي المسارات، والقوائم هي المواقع داخل المسار
        self.demo_map_1 = { 
    #      0(أعلى),1,2,3,4,5,6,7,8,9(أسفل)      المواقع  position
    1   : [0,0,0,0,0,0,0,0,0,0] , # المسار Lane
    2   : [0,0,0,0,0,0,0,0,0,0] ,
    3   : [0,0,0,0,0,0,0,0,0,0] ,
    4   : [0,0,0,0,0,0,0,0,0,0] }
        self.demo_map_2 = {
    #      0(أعلى),1,2,3,4,5,6,7,8,9(أسفل)      المواقع  position
    5   : [0,0,0,0,0,0,0,0,0,0] , # المسار Lane
    6   : [0,0,0,0,0,0,0,0,0,0] ,
    7   : [0,0,0,0,0,0,0,0,0,0] ,
    8   : [0,0,0,0,0,0,0,0,0,0] 
        }
    
    def one_player_or_two_player(self,nem_player) :
        """صنع خريطة اللعبة علي حسب اختيار اللاعب"""
        if nem_player == 1 :
            self.map_1 , self.map_2 = self.demo_map_1 , self.demo_map_2
        else :  
            self.map_1 = self.demo_map_1
            
    def Ai_for_one_player(self) :
        """الوظيفة الكاملة للتحكم في سيارات اللعبة"""
        nem_of_cars =  random.randint(0,3)
        self.put_cars(nem_of_cars)
        self.car_moves()

    def is_path_blocked(self, target_lane_key, target_position_index):
        """
        [الدالة المصححة]
        التحقق مما إذا كان وضع عائق سيغلق المسار على اللاعب.
        تفترض أن اللاعب يبدأ من أسفل الخريطة (آخر موقع) ويحتاج للوصول إلى أعلاها (الموقع 0).
        """
        
        # 1. إنشاء نسخة مؤقتة من الخريطة للاختبار عليها
        # map_keys سيكون [1, 2, 3, 4]
        # lanes_list سيكون [[...], [...], [...], [...]]
        map_keys = sorted(self.map_1.keys())
        lanes_list = [self.map_1[key][:] for key in map_keys]
        
        # تحويل مفتاح المسار (e.g., 1) إلى فهرس قائمة (e.g., 0)
        try:
            target_lane_index = map_keys.index(target_lane_key)
        except ValueError:
            return True # مفتاح المسار غير صالح

        # 2. التحقق مما إذا كان المكان مشغولاً بالفعل
        if lanes_list[target_lane_index][target_position_index] == 1:
            return True

        # 3. وضع العائق المؤقت
        lanes_list[target_lane_index][target_position_index] = 1
        
        # 4. إعداد خوارزمية BFS
        num_lanes = len(lanes_list)
        num_positions = len(lanes_list[0])
        
        # نقطة البداية: أسفل الخريطة (آخر فهرس)
        start_pos = num_positions - 1
        # نقطة النهاية: أعلى الخريطة (فهرس 0)
        end_pos = 0
        
        # قائمة الانتظار تبدأ من كل الخلايا المتاحة في الأسفل
        queue = deque([(lane_idx, start_pos) for lane_idx in range(num_lanes) if lanes_list[lane_idx][start_pos] == 0])
        visited = set(queue)

        # 5. بدء البحث
        while queue:
            lane_idx, pos_idx = queue.popleft()
            
            # إذا وصلنا إلى الأعلى، فهناك مسار متاح
            if pos_idx == end_pos:
                return False # المسار غير مغلق

            # استكشاف الجيران: التحرك للأمام، والتحرك لليسار، والتحرك لليمين
            # (dl, dp) = (التغير في المسار, التغير في الموقع)
            for dl, dp in [(0, -1), (-1, 0), (1, 0)]: # (للأمام), (لليسار), (لليمين)
                new_lane, new_pos = lane_idx + dl, pos_idx + dp

                # التحقق من أن الحركة ضمن حدود الخريطة
                if 0 <= new_lane < num_lanes and 0 <= new_pos < num_positions:
                    # التحقق من أن المكان ليس عائقًا ولم تتم زيارته
                    if lanes_list[new_lane][new_pos] == 0 and (new_lane, new_pos) not in visited:
                        visited.add((new_lane, new_pos))
                        queue.append((new_lane, new_pos))
                        
        # 6. إذا انتهى البحث ولم نصل للنهاية، فالطريق مغلق
        return True

    def put_cars(self,nember_of_cars) :
        """وضع السيارات في الخريطة لوضعها في اللعبة"""
        available_lanes = list(self.map_1.keys())
        
        if nember_of_cars == 0 :
            return
            
        chosen_lanes = random.choices(available_lanes, k=nember_of_cars)
        
        for lane_key in chosen_lanes:
            # وضع السيارة دائمًا في أعلى المسار (الموقع 0)
            position_index = 0
            
            # التحقق باستخدام الدالة المصححة
            if not self.is_path_blocked(lane_key, position_index):
                # إذا كان المسار لن يغلق، ضع السيارة
                self.map_1[lane_key][position_index] = 1
                self.active_car_1(lane_key)
                self.active_car_2(lane_key)
            else:
                # إذا كان المسار سيُغلق، تجاهل وضع هذه السيارة
                pass

    def car_moves(self):
        """تحريك السيارات في الخريطة خطوة واحدة للأسفل"""
        for lane_key in self.map_1:
            # إزالة آخر عنصر وإضافة 0 في البداية لتحريك السيارة للأسفل
            self.map_1[lane_key] = [0] + self.map_1[lane_key][:-1]
            
    def active_car_1(self,cl) :
        """تفعيل السيارة في اللعبة الرئيسية بناءً على مفتاح المسار"""
        clm = {1: 75, 2: 225, 3: 375, 4: 525}
        if cl in clm:
            self.cars.Set_computer_cars(clm[cl])

    def active_car_2(self,cl) :
        clm = {1: 675, 2: 825, 3: 975, 4: 1125}
        if cl in clm:
            self.cars_2.Set_computer_cars(clm[cl])  

