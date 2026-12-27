# Hierarchical Inheritance

class Animal:
  def __init__(self,drink,breath):
    self.drink = drink
    self.breath = breath


class Dog(Animal):
  def __init__(self,drink,breath,bark,bite):
    super().__init__(drink,breath)
    self.bark = bark
    self.bite = bite

class Cat(Animal):
  def __init__(self,drink,breath,meow,scratch):
    super().__init__(drink,breath)
    self.meow = meow
    self.scratch = scratch

d1 = Dog("Dog is Drinking","Dog is Breathing","Dog is Barking","Dog is Bitting")
print(d1.__dict__)
c1 = Cat("Cat is Drinking","Cat is Breathing","Cat is Meowing","Cat is Scratching")
print(c1.__dict__)