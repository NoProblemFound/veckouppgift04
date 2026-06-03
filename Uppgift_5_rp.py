import turtle as t

#1 Rita en kvadrat med längd l
def draw_square(l):
    for x in range(4):
        t.forward(l)
        t.left(90)


#2 Lyfta upp penna och flyttar den till koordinat x,y. Sätter ner pennan
def move_pen(x,y):
    t.penup()
    t.goto(x,y)
    t.pendown()

#3 Rita en cirkel med parametrar length, angle, rep
def draw_circle(length, angle, rep):
    for x in range(rep):
        t.forward(length)
        t.right(angle)

#4 Rita PYTHON
def draw_a_ord():
    draw_P()
    draw_Y()
    draw_T()
    draw_H()
    draw_O()
    draw_N()

def draw_P():
    move_pen(-400,100) #new start position
    t.right(90)
    t.forward(200)
    move_pen(-400,100)
    t.left(90)
    draw_circle(16,15,13)
    t.left(195)

def draw_Y():
    move_pen(-320,100)
    t.right(60)
    t.forward(120)
    t.left(120)
    t.forward(120)
    move_pen(-260,-3.92)
    t.right(150)
    t.forward(96.08)

def draw_T():
    move_pen(-170,100)
    t.left(90)
    t.forward(120)
    move_pen(-110,100)
    t.right(90)
    t.forward(200)

def draw_H():
    move_pen(-10,100)
    t.forward(200)
    move_pen(100, 100)
    t.forward(200)
    move_pen(-10,0)
    t.left(90)
    t.forward(110)

def draw_O():
    move_pen(130,39)
    t.left(90)
    draw_circle(15,15,12)
    t.forward(90)
    draw_circle(15,15,12)
    t.forward(90)

def draw_N():
    move_pen(280,-100)
    t.forward(200)
    t.right(150)
    t.forward(230.94)
    t.left(150)
    t.forward(200)

#draw_circle(20, 30, 7)
draw_a_ord()

t.mainloop()