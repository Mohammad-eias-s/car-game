import pygame
import math

pygame.init()

# إعدادات الشاشة
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("ترتيب Rects في شبكة")

# قائمة الـ Rects (يمكن أن يكون عددها أي شيء)
number_of_rects = 20  # غيّر هذا الرقم لترى الفرق
rects = []
rect_width = 80
rect_height = 50
margin = 10 # مسافة بين الـ Rects

# --- حسابات الشبكة ---
# حساب عدد الأعمدة الممكنة في عرض الشاشة
cols = (screen_width - margin) // (rect_width + margin)
if cols == 0: cols = 1 # على الأقل عمود واحد

# حساب عدد الصفوف المطلوبة
rows = math.ceil(number_of_rects / cols)

# إنشاء وتوزيع الـ Rects
for i in range(number_of_rects):
    # حساب الصف والعمود الحالي
    current_col = i % cols
    print(current_col)
    current_row = i // cols
    print(current_row)

    # حساب إحداثيات (x, y)
    x = margin + current_col * (rect_width + margin)
    print(x)
    y = margin + current_row * (rect_height + margin)
    print(y)

    # إنشاء الـ Rect وإضافته للقائمة
    new_rect = pygame.Rect(x, y, rect_width, rect_height)
    rects.append(new_rect)


# حلقة اللعبة الرئيسية
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # الرسم على الشاشة
    screen.fill((20, 20, 40))  # لون خلفية أزرق غامق

    # رسم كل الـ Rects في القائمة
    for rect in rects:
        pygame.draw.rect(screen, (100, 200, 150), rect) # لون أخضر فاتح

    pygame.display.flip()

pygame.quit()