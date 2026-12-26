#Phone Book App

class Phonebook:
  phone_directory = []

  def __init__(self,name,ph_number):
    self.name = name
    self.phone = ph_number
    Phonebook.phone_directory.append(self)

  def show_contact(self):
    return f"Name: {self.name}, Contact Number: {self.phone}"

  @classmethod
  def show_all_contact(cls):
    if len(cls.phone_directory) == 0:
      print("No contacts found in the directory!")
    else:
      for contact in cls.phone_directory:
        print(contact.show_contact())
  @classmethod
  def search(cls,search_name):
    for contact in cls.phone_directory:
      if contact.name.lower() == search_name.lower():
        return contact.phone
      
    return f"No Contact found for {search_name}"

  @staticmethod
  def validate_num(number):
    if len(number) >= 8 and number.isdigit():
      return True
    else:
      return False
    
contacts = int(input("Enter how many contacts you want to add: "))  
for i in range(contacts):
  name = input("Enter the name of the contact:")
  ph_no = input("Enter the number of the contact: ")
  if Phonebook.validate_num(ph_no):
    Phonebook(name,ph_no)
  else:
    print(f"Invalid phone number for {name},Phone number should be atleast 8 digit or above and should contains digits.")
# print(person1.show_contact())
# print(person2.show_contact())
# person1.show_all_contact()
Phonebook.show_all_contact()