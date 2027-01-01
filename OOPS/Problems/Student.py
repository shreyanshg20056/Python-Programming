class Student_Information:
  def __init__(self,name,roll,age,course):
    self.name = name
    self.roll = roll
    self.age = age
    self.course = course

  def display(self):
    return f"Name : {self.name} \n Roll Number: {self.roll} \n Age: {self.age} \n Course: {self.course}"

  # def update(self,uname,uroll,uage,ucourse):
  #   self.uname = uname
  #   self.uroll = uroll
  #   self.uage = uage
  #   self.ucourse = ucourse
  #   self.name = uname
  #   self.roll = uroll
  #   self.age = uage
  #   self.course = ucourse
    # return f"Name : {self.uname} \n Roll Number: {self.uroll} \n Age: {self.uage} \n Course: {self.ucourse}"
  
  def update(self,name,roll,age,course):
      self.name = name
      self.roll = roll
      self.age = age
      self.course = course

std1 = Student_Information("Rahul",101,21,"Btech")
print(std1.display())
std1.update("Rahul",102,21,"Bca")
# print(res)
print(std1.display())

# n = int(input("Enter How many Students: "))
# for i in range(1,n+1):
#    name = input("Enter Student Name: ")
#    roll = input("Enter Student Roll Number: ")
#    age = input("Enter Student Age: ")
#    course = input("Enter Student Course: ")
#    if len(name) == name.isdigit():
#       print("Name Should Not Be In Digit")
#    elif len(roll) == roll.isalpha():
#       print("Name Should Not Be In Alphabet")
#    elif len(roll) == roll.isalpha():
#       print("Name Should Not Be In Alphabet")
#    elif len(course) == course.isdigit():
#           print("Course Should Not Be In Digit")
#           Student_Information(name,roll,age,course)