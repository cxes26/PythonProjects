import turtle as t
t.title("Panda")

turtle = t.Turtle( )
screen = t.Screen( )
screen.setup(width=400, height=400)
screen.bgcolor("lightgray")

def draw_circle(colour, radius):
    turtle.fillcolor(colour)
    turtle.begin_fill()
    turtle.circle(radius)
    turtle.end_fill()

def draw_face():
  turtle.up()
  turtle.setpos(0,35)
  turtle.down()
  draw_circle('White', 40)

def draw_ears():
  turtle.up()
  turtle.setpos(-35,95)
  turtle.down()
  draw_circle('Black', 15)

  turtle.up()
  turtle.setpos(35,95)
  turtle.down()
  draw_circle('Black', 15)

def draw_eyes_black():
  turtle.up()
  turtle.setpos(-18,75)
  turtle.down()
  draw_circle('Black', 8)

  turtle.up()
  turtle.setpos(18,75)
  turtle.down()
  draw_circle('Black', 8)

def draw_eyes_white():
  turtle.up()
  turtle.setpos(-18,77)
  turtle.down()
  draw_circle('White', 4)

  turtle.up()
  turtle.setpos(18,77)
  turtle.down()
  draw_circle('White', 4)

def draw_nose():
  turtle.up()
  turtle.setpos(0,55)
  turtle.down()
  draw_circle('Black', 5)

def draw_mouth():
  turtle.up()
  turtle.setpos(0,55)
  turtle.down()
  turtle.right(90)
  turtle.circle(5, 180)
  turtle.up()
  turtle.setpos(0,55)
  turtle.down()
  turtle.left(360)
  turtle.circle(5, -180)

def draw_panda():
 draw_face()
 draw_ears()
 draw_eyes_black()
 draw_eyes_white()
 draw_nose()
 draw_mouth()
draw_panda()
 
turtle.penup()
turtle.goto(5, -20)
turtle.pendown()
turtle.write("PANDA!!!!!", move=False, align="center" , font=("Arial", 20, "bold" ))
turtle.hideturtle()
t.done()