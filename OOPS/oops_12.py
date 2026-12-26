# Single Inheritance

class Vehicle:
  Company = "XYZ Motors"

  def __init__(self,n_wheels,n_seats,mileage):
    self.n_wheels = n_wheels
    self.n_seats = n_seats
    self.mileage = mileage
    print("init of Vehicle")


  def det_details(self):
    return f"This Vehicle has {self.n_wheels} wheels,{self.n_seats} seats and provide a mileage of {self.mileage}"

class Car(Vehicle):
  def __init__(self,car_type,drive_type,wheels,seats,mileage):
    print("init of car")
    self.car_type = car_type
    self.drive_type = drive_type
    # Vehicle.__init__(self,4,5,21)
    # or
    super().__init__(wheels,seats,mileage)


# v1 = Vehicle(4,5,21)
# print(v1.det_details())
# v2 = Vehicle(2,2,15)
# print(v2.det_details())
c1 = Car("SUV","Manual",4,5,25)
print(c1.car_type)
print(c1.drive_type)
print(c1.det_details())
print(c1.__dict__)
