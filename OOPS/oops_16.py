# Hybrid Inheritance

class AB:
   
  def ab(self):
   print("a and b")

class A(AB):
  def a(self):
   print("a")

class B(AB):
  def b(self):
   print("b")

class C(A,B):
  def c(self):
   print("c = a + b")

ab1 = AB()
print(ab1)
a1 = A()
print(a1)
b1 = B()
print(b1)
c1 = C()
print(c1)