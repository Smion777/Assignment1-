from turtle import *

def draw_cat_head():
    speed(6)
    bgcolor("light blue")
    pensize(3)
    
    # 猫头
    penup()
    goto(0, -100)
    pendown()
    color("black", "light yellow")
    begin_fill()
    circle(100)  # 猫脸
    end_fill()
    
    # 左耳
    penup()
    goto(-40, 80)
    pendown()
    begin_fill()
    goto(-60, 180)
    goto(-20, 120)
    goto(-40, 80)
    end_fill()
    
    # 右耳
    penup()
    goto(40, 80)
    pendown()
    begin_fill()
    goto(60, 180)
    goto(20, 120)
    goto(40, 80)
    end_fill()
    
    # 左眼
    penup()
    goto(-40, 20)
    pendown()
    color("black", "white")
    begin_fill()
    circle(20)
    end_fill()
    
    # 左眼仁
    penup()
    goto(-40, 30)
    pendown()
    color("black")
    begin_fill()
    circle(10)
    end_fill()
    
    # 右眼
    penup()
    goto(40, 20)
    pendown()
    color("black", "white")
    begin_fill()
    circle(20)
    end_fill()
    
    # 右眼仁
    penup()
    goto(40, 30)
    pendown()
    color("black")
    begin_fill()
    circle(10)
    end_fill()
    
    # 鼻子
    penup()
    goto(0, 0)
    pendown()
    color("black", "pink")
    begin_fill()
    circle(10)
    end_fill()
    
    # 嘴
    penup()
    goto(-20, -20)
    pendown()
    goto(0, -30)
    goto(20, -20)
    

    # 左胡子
    penup()
    goto(-20, -15)
    pendown()
    goto(-60, -10)
    penup()
    goto(-20, -20)
    pendown()
    goto(-60, -20)
    
    # 右胡子
    penup()
    goto(20, -15)
    pendown()
    goto(60, -10)
    penup()
    goto(20, -20)
    pendown()
    goto(60, -20)
    
   
    hideturtle()
    done()


draw_cat_head()