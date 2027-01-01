class MobileInformation:
  def __init__(self,brand,model,price):
    self.brand = brand
    self.model = model
    self.price = price

  def mobile_info(self):
    return f"Mobile Brand: {self.brand}\nMobile Model:{self.model}\nMobile Price:{self.price}"

  def change_price(self,uprice):
    if uprice > 0:
      self.price = uprice
      return f"Mobile Brand: {self.brand}\nMobile Model:{self.model}\nMobile Price:{self.price}"
    elif uprice == 0:
      return f"Mobile Price Cannot Be Zero"
    else:
      return f"Mobile Price Cannot Be Negative"


mb1 = MobileInformation("Samsung","S26",150000)
print("+-------------------------------------------+")
print("Mobile Information:-")
print("+-------------------------------------------+")
print(mb1.mobile_info())  
print("+-------------------------------------------+")
print("Updated Mobile Information:-")
print("+-------------------------------------------+")
print(mb1.change_price(0))
print("+-------------------------------------------+")
