# Method Overriding
# It works as if a child class want to access parent class methods 
# such as working_hours it can but we can override by making of same name
# of method in child class and thats what called method overriding in Python.

class Employee:
  def working_hours(self):
    return 45

class Intern(Employee):
  def working_hours(self):
    return 40

i1 = Intern()
print(i1.working_hours())