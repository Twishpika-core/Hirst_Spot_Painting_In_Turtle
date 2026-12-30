import random
import turtle as t
# import colorgram


tim = t.Turtle()
tim.speed("fastest")
t.colormode(255)

# Extract RGB colours from the reference image:
# colors = colorgram.extract("image.jpg", 30)
# color_list = []
# for color in colors:
#     r = color.rgb.r
#     g = color.rgb.g
#     b = color.rgb.b
#     color_list.append((r, g, b))

color_list = [
    (185, 177, 165), (139, 89, 57), (51, 31, 24), (138, 67, 83),
    (53, 99, 130), (13, 51, 39), (220, 161, 13), (202, 195, 169),
    (60, 27, 38), (21, 36, 57), (167, 174, 184), (159, 174, 164),
    (190, 161, 170), (182, 97, 117), (149, 31, 13), (67, 115, 63),
    (100, 43, 58), (219, 203, 207), (25, 92, 36), (76, 99, 5),
    (191, 104, 87), (174, 201, 196), (211, 182, 189), (17, 80, 87),
    (184, 189, 201), (110, 119, 171), (210, 183, 179)
]

screen = t.Screen()


def start_pos(y):
    tim.penup()
    tim.goto(-250, y + 50)
    tim.pendown()


tim.hideturtle()
tim.penup()
tim.goto(-250, -250)
tim.pendown()

for i in range(10):
    start_pos(tim.ycor())

    for j in range(10):
        tim.dot(20, random.choice(color_list))
        tim.penup()
        tim.forward(50)
        tim.pendown()

screen.exitonclick()
