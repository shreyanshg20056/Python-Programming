# Multiple Inheritance

class A:
  def state1(self):
    print("State 1 Present")

  def state2(self):
    print("State 2 Present")

  def state3(self):
    print("State 3 Present")

class B:

  def state4(self):
      print("State 4 Present")
  
  def state5(self):
      print("State 5 Present")

class C(A,B):

   def state6(self):
      print("State 6 Present")

a = A()
b = B()
c = C()

c.state1()
c.state2()
c.state3()
c.state4()
c.state5()
c.state6()