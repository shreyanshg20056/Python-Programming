# Initializer(__init__() Method)

class MyStudent:
  """
  This is a class Student to manage info and activities of student.
  """
  def __init__(self,name,roll):
    self.name = name
    self.roll = roll

  
S1 = MyStudent("John",101)
S2 = MyStudent("Max",102)
print(S1.name,S1.roll)
print(S2.name,S2.roll)
print(S1.__dict__)
print(S2.__dict__)