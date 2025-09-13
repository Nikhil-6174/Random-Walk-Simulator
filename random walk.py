from turtle import Turtle, Screen
from random import choice, randint

tom = Turtle()
tom.shape('turtle')
tom.speed(0)
to_do = ['tom.fd(randint(1,50))','tom.left(randint(1,90))','tom.right(randint(1,90))','tom.bk(randint(1,50))']

while True:
        # choice(to_do)
        toss=choice([1,2,3,4])
        if toss==1:
                tom.fd(randint(1,50))
        elif toss==2:
                tom.left(randint(1,90))
        elif toss==3:
                tom.right(randint(1,90))
        else:
                tom.bk(randint(1,50))

        tom.pencolor(choice(['Green','Red','Yellow','Orange','Black','Brown','Grey','Blue','Cyan','Magenta','Pink']))

        if tom.xcor()>500 or tom.xcor()<-500 or tom.ycor()>500 or tom.ycor()<-500:
                tom.goto(0,0)

screen = Screen()
screen.exitonclick()