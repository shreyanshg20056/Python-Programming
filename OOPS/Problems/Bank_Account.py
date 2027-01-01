class BankAccount:
  def __init__(self,accname,balance):
    self.accname = accname
    self.balance = balance

  def deposit(self,dep_amount):
    if dep_amount < 0:
        return f"Deposit Amount Cannot Be Negative \n Your Current Balance: {self.balance}"
    elif dep_amount == 0:
        return f"Your Current Balance: {self.balance}"
    else:
     self.balance += dep_amount
     return f"You Deposited Rs. {dep_amount}\n Your Current Balance: {self.balance}"
  
  def withdrawal(self,with_amount):
    if with_amount > self.balance:
      return f"Your Account Balance Is Insufficient For Withdrawal  \n Your Current Balance: {self.balance}"
    elif with_amount < 0:
      return f"Your Account Balance Is Insufficient For Withdrawal \n Your Current Balance: {self.balance}"
    elif with_amount == 0:
      return f"You Cannot Withrawal Rs.{with_amount} Withdrawal Amount Must Be Minimum Rs. 1\n Your Current Balance: {self.balance}"
    else:
      self.balance -= with_amount
      return f"You Withdrawal Rs. {with_amount}\n Your Current Balance: {self.balance}"

  def display(self):
    return f"Account Holder's Name: {self.accname} \n Account Balance: {self.balance}" 

acc1 = BankAccount("Rohit",500)
print(acc1.display())
print(acc1.deposit(-100))
print(acc1.withdrawal(0))
