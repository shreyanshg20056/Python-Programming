# Class Variable

class Student:
  """
  This is a class Student to manage info and activities of student.
  """
  college = "MPCPS"
  departments = {'BBA','BCA','BTECH'}

  def __init__(self,name,roll):
    self.name = name
    self.roll = roll

S1 = Student("John",101)
print(S1.name,S1.roll,S1.college,S1.departments)