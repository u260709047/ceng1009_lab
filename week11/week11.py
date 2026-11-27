# def fizzbuzz(n):
#     for i in range(n+1):
#         if i % 15 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("fizz")
#         elif i % 5 == 0:
#             print("buzz")
#         else:
#             print(i)
#
# fizzbuzz(30)
# def alternatecase(string, newstring):
#     newstring = ""
#     for i in range(len(string)):
#         if i % 2 == 0:
#             newstring = newstring + string[i].upper()
#         else:
#             newstring = newstring + string[i].lower()
#     print(newstring)
# alternatecase("hello", "")
# import turtle
# def draw_polygon(t, sides, length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
# wn = turtle.Screen()
# turtle.penup()
# turtle.backward(150)
# turtle.pendown()
# turtle.color("red")
# draw_polygon(turtle, sides=3, length=60)
# turtle.penup()
# turtle.forward(120)
# turtle.pendown()
# turtle.color("yellow")
# # draw_polygon(turtle, sides=4, length=60)
# # turtle.penup()
# # turtle.forward(120)
# # turtle.pendown()
# # turtle.color("blue")
# # draw_polygon(turtle, sides=5, length=60)
#
# wn.exitonclick()
import turtle


# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#     t.end_fill()
#     t.penup()
#     t.forward(70)
#     t.pendown()
#
# turtle.Turtle
# filled_square(turtle, 50, 'red')
# filled_square(turtle, 50, 'blue')
# filled_square(turtle, 50, 'red')
# filled_square(turtle, 50, 'blue')
# # filled_square(turtle, 50, 'red')
#
def drawsquare(t, side):
     t.pensize(2)
     for i in range(4):
         t.fd(side)
         t.lt(90)
#
# def drawpattern(t, side):
#     for i in range(12):
#         drawsquare(t, side)
#         turtle.lt(30)
# wn = turtle.Screen()
# drawpattern(turtle, 50)
# wn.exitonclick()
wn = turtle.Screen()

def drawchecker(t, side):
    for i in range(3):
        drawsquare(t, side)
        t.fd(side)
        t.begin_fill()
        drawsquare(t, side)
        t.end_fill()
        t.fd(side)
    t.backward(side * 6)
    t.right(90)
    t.fd(side)
    t.left(90)
    for i in range(3):
        t.begin_fill()
        drawsquare(t, side)
        t.end_fill()
        t.fd(side)
        drawsquare(t, side)
        t.fd(side)
    t.backward(side * 6)
    t.right(90)
    t.fd(side)
    t.left(90)
for i in range(3):
    drawchecker(turtle, 50)

wn.exitonclick()