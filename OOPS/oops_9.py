# Static Method
class MyStudent:
  """
  This is a class Student to manage info and activities of student.
  """
  college = "MPCPS"
  Departments = {"BCA","BTECH","BBA"}
  def __init__(self,name,roll):
    self.name = name
    self.roll = roll
    print(self.name)

  @staticmethod
  def greet():
    print(f"Welcome To The College!!")

  @classmethod
  def departments(cls):
    # print(f"Welcome To The {cls.college} College!!")
    print(f"The Departments in {cls.college} are:")
    for department in cls.Departments:
      print(department)

  
S1 = MyStudent("John",101)
S2 = MyStudent("Max",102)
S1.greet()
S1.departments()