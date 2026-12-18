# In This Code I Chose To Make Program User Input Program.
Student_marks = {"Alice":78,"Sam":89,"John":77,"Jennifer":82}
search = input("\nEnter Student Name To Search: ")
if search in Student_marks:
  print("Marks:",Student_marks[search])
else:
  print("Student Not Found!!")