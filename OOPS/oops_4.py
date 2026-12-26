class Student:
    pass

student1 = Student()
student2 = Student()

student1.name = "John"
student2.name = "Max"
student1.roll = 101
student2.roll = 102

print(student1.roll)
print(student1.name)
print(student2.roll)
print(student2.name)
print(student1.__dict__)
print(student2.__dict__)