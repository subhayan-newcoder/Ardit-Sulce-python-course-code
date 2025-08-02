from random import randint
import turtle

class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"This is a point of coordinate {self.x}, {self.y}"

    def point_in_rec(self, rectangle):
        if rectangle.point1.x <= self.x <= rectangle.point2.x and rectangle.point1.y <= self.y <= rectangle.point2.y:
            return True
        else:
            return False
        
    def distance_from_point(self, point):
        return ((self.x - point.x) ** 2 + (self.y - point.y) ** 2) ** 0.5

class Rectangle:

    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2

    def __repr__(self):
        return f"Rectangle Coordinates : ({self.point1.x}, {self.point1.y}), ({self.point2.x}, {self.point2.y})"
    
    def area(self):
        return (self.point2.x - self.point1.x) * (self.point2.y - self.point1.y)
    

class GuiRectangle(Rectangle):

    def draw(self,canvas):
        canvas.penup()
        canvas.goto(self.point1.x, self.point1.y)
        canvas.pendown()
        canvas.goto(self.point2.x, self.point1.y)
        canvas.left(90)
        canvas.goto(self.point2.x, self.point2.y)
        canvas.left(90)
        canvas.goto(self.point1.x, self.point2.y)
        canvas.left(90)
        canvas.goto(self.point1.x, self.point1.y)

class GuiPoint(Point):

    def draw(self, canvas):
        canvas.penup()
        canvas.goto(self.x, self.y)
        canvas.pendown()
        canvas.dot(5, "red")




def main():

    rectangle = GuiRectangle(Point(randint(0,200) , randint(0,200)), Point(randint(201,400), randint(201,400)))
    print(rectangle)

    p = GuiPoint( float(input("Guess x: ")) , float(input("Guess y: ")))

    area = float(input("Guess Area: "))
    
    print(f"Your point is inside the rectangle : {p.point_in_rec(rectangle)}")
    
    print(f"Your area is off by: {rectangle.area() - area}")

    canvas = turtle.Turtle()
    rectangle.draw(canvas)
    p.draw(canvas)

    turtle.done()

if __name__ == "__main__":
    main()
