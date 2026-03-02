import turtle as trtl

print("""Controls are as follows:
          w - Up
          a - Left
          s - Down
          d - Right
          
          Try and reach the small gray box!""")

#----- maze and turtle config variables
screen_h = 400
screen_w = 420
startx = -100
starty = -100
turtle_scale = 1.5

map=["assets/maze1.png","assets/maze2.png","assets/maze3.png","assets/maze4.png"]
n=0
#----- opens new map

def nextMap():
  global map
  global n
  if robot.distance(goal)<50:
    n+=1
    if n==4:
      n=0
    if n==1:
      goal.teleport(0,50)
    else:
      goal.teleport(100,100)
    wn.bgpic(map[n])
    robot.teleport(startx,starty)
    robot.clear()
      

#------ robot commands
def up():
  robot.seth(90)
  robot.dot(10)
  robot.fd(50)
  nextMap()

def left():
  robot.seth(180)
  robot.dot(10)
  robot.fd(50)
  nextMap()

def right():
  robot.seth(0)
  robot.dot(10)
  robot.fd(50)
  nextMap()
  
def down():
  robot.seth(270)
  robot.dot(10)
  robot.fd(50)
  nextMap()

"""
def touchBlak():
  if blak.distance(robot)<50:
    robot.teleport(-100,-100)
"""    

#----- init screen
wn = trtl.Screen()
wn.setup(width=screen_w, height=screen_h)
robot_image = "assets/robot.gif"
wn.addshape(robot_image)

#----- init robot
robot = trtl.Turtle(shape=robot_image)
robot.hideturtle()
robot.color("darkorchid")
robot.pencolor("darkorchid")
robot.penup()
robot.setheading(90)
robot.turtlesize(turtle_scale, turtle_scale)
robot.goto(startx, starty)
robot.speed(2)
robot.showturtle()

#----- goal turtle
endx=100
endy=100
goal=trtl.Turtle(shape="square")
goal.color("darkgray")
goal.teleport(endx,endy)

""" Ran out of time*

#----- black space turtles
blak=trtl.Turtle(shape="square")
blak.color("black")
blak.teleport(-100,0)
"""

#---- TODO: change maze here
wn.bgpic("assets/maze1.png") # other file names should be maze2.png, maze3.png

#---- TODO: begin robot movement here
# move robot forward with move()
# turn robot left with turn_left()
# sample for loop:
#Maze 1
wn.listen()
wn.onkey(up,"w")
wn.onkey(right,"d")
wn.onkey(down,"s")
wn.onkey(left,"a")

"""
  OLD METHOD BEFORE USER INPUT
while(True):
  robot.clear()
  #maze1
  for i in range(2):
    for i in range(4):
      up()
    turn_right()
  robot.teleport(startx,starty)
  robot.clear()
  wn.bgpic("assets/maze2.png")
  robot.seth(90)
  for i in range(3):
    up()
  turn_right()
  for i in range(2):
    up()
  robot.teleport(startx,starty)
  robot.clear()
  wn.bgpic("assets\maze3.png")
  robot.seth(90)
  for i in range(4):
    up()
    turn_right()
    up()
    turn_left()
  robot.seth(90)
  #maze 4
  wn.bgpic("assets/maze4.png")
  robot.teleport(startx,starty)
  robot.clear()
  for i in range(2):
    up()
    up()
    turn_right()
  robot.seth(90)
  up()
  turn_right()
  up()
  turn_left()
  up()
  turn_right()
  up()
      
  robot.seth(90)
  robot.teleport(startx,starty)
  wn.bgpic("assets/maze1.png")
"""


  


#---- end robot movement 
wn.mainloop()
