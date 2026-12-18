# Enumerate Function In Python
# The enumerate function is a built-in function in Python that 
# allows you to loop over a sequence (such as list,tuple or string) 
# and get the index and value of each element in the sequence at the same time.

marks = [1,2,5,3,7,8,4,6,9]

# for index,i in enumerate(marks):
#   print(i)
#   if index == 4:
#     print("Welcome To The New World!!")

# We can also do this:
for index,i in enumerate(marks,start=2):
  print(i)
  if index == 4:
    print("Welcome To The New World!!")