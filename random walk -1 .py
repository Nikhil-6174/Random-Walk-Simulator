import turtle as t
from random import choice, randint

tom = t.Turtle()
tom.shape('turtle')
tom.speed(0)
tom.pensize(5)
t.colormode(255)

def random_colors():
        r = randint(0,255)
        g = randint(0,255)
        b = randint(0,255)
        return(r,g,b)        

while True:
        toss=choice([1,2,3])
        if toss==1:
                tom.fd(randint(1,50))
        elif toss==2:
                tom.left(randint(1,90))
        elif toss==3:
                tom.right(randint(1,90))
        else:
                tom.bk(randint(1,50))
        tom.pencolor(random_colors())

        if tom.xcor()>500 or tom.xcor()<-500 or tom.ycor()>500 or tom.ycor()<-500:
                tom.goto(0,0)

