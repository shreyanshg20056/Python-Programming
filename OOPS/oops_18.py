# Method Overloading
# In Python, Method Overloading is not supported 
# so if we create two functions of the same name 
# then last written function only runs for it

class A:
  def add(self,n1,n2):
    return n1 + n2

  def add(self,n1,n2,n3):
    return n1 + n2 + n3

a1 = A()
print(a1.add(4,7,2))
