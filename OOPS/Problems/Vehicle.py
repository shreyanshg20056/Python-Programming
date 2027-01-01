class Vehicle_Information:
  def __init__(self,regno,brand,model,price):
    self.regno = regno
    self.brand = brand
    self.model = model
    self.price = price
  
  def Vehicle_Info(self):
    return f"Vehicle Registration Number: {self.regno}\nVehicle Brand: {self.brand}\nVehicle Model: {self.model}\nVehicle Price: {self.price}"

  def Update(self,brand,model,price):
    if price < 0:
      return "The Price To Be Updated Cannot be Negative"
    elif price == 0:
      return "The Price To Be Updated Cannot be Zero"
    else:
      self.brand = brand
      self.model = model      
      self.price = price
      return f"Vehicle Registration Number: {self.regno}\nVehicle Brand: {self.brand}\nVehicle Model: {self.model}\nVehicle Price: {self.price}"

  
vh1 = Vehicle_Information(1000,"TATA","Sierra",1159000)
print("+------------------------------------------------+")
print("Vehicle Information")
print("+------------------------------------------------+")
print(vh1.Vehicle_Info())
print("+------------------------------------------------+")
print("Vehicle Updated Information")
print("+------------------------------------------------+")
print(vh1.Update("TATA","Harrier",1300000))
print("+------------------------------------------------+")