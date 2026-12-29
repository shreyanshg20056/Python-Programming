# Abstract Class

from my_abstract_class import Shape

class Square(Shape):
  def __init__(self,side):
    self.side = side

  def area(self):
    return self.side ** 2

class Rectangle(Shape):
  def __init__(self,length,breadth):
    self.length = length
    self.breadth = breadth

  def area(self):
    return self.length * self.breadth

class Circle(Shape):
  def __init__(self,radius):
    self.radius = radius

  def area(self):
    return (self.radius ** 2) * 3.14

sq1 = Square(5)
print(sq1.area())

rc1 = Rectangle(5,8)
print(rc1.area())

cl1 = Circle(10)
print(cl1.area())