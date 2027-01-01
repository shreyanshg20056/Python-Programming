class EmployeeInformation:

  def __init__(self,empid,empname,empsalary):
    # l = []
    self.empid = empid
    self.empname = empname
    self.empsalary = empsalary
    # l.append(empid)
    # l.append(empname)
    # l.append(empsalary)

  def display(self):
    return f"Employee Id: {self.empid}\nEmployee Name:{self.empname}\nEmployee Salary:{self.empsalary}"

  def increment(self,increase):
    if increase == 0:
      return f"No Increment Added To Employee Salary.\nIncrement Value Should Be Minimum Rs.1\nEmployee Current Salary:Rs:{self.empsalary}"
    elif increase < 0:
      return f"Increment cannot be in negative\nEmployee Current Salary:Rs:{self.empsalary}"
    else:
      self.empsalary += increase
    return f"Your Salary is incremented by Rs.{increase} \nEmployee Updated Salary:{self.empsalary}"

  def decrement(self,decrease):
    if decrease == 0:
      return f"Decrement Value Should Be Minimum Rs.1\nEmployee Current Salary:{self.empsalary}"
    elif decrease < 0 and self.empsalary > decrease:
      return f"Decrement cannot be in negative\nEmployee Current Salary:{self.empsalary}"
    elif decrease > self.empsalary:
      return f"Decrement cannot be larger than salary amount\nEmployee Current Salary:{self.empsalary}"
    elif self.empsalary > decrease and self.empsalary == decrease:
      self.empsalary -= decrease
    return f"Your Salary is Decremented by Rs.{decrease} \nEmployee Updated Salary:{self.empsalary}\n"

  
emp1 = EmployeeInformation(1,'Rahul',25000)
emp2 = EmployeeInformation(2,'Ragini',20000)
print(emp1.display())
print(emp1.increment(5000))
print(emp1.decrement(30000))

print(emp2.display())
print(emp2.increment(5000))
print(emp2.decrement(50000))