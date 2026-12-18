# Shorthand If Else Statement means:
# If...Else in One Line
# A shorthand syntax can be a convenient way to write simple if-else statements,
# Especially when you want to assign a value to a variable based on a condition.
# However,its not suitable for more complex situations where you 
# need to execute multiple statements or perform more complex logic.
# In those cases,its best to use the full if else syntax.  
a = 29034567
b = 8778
print("A") if a>b else print("=") if a == b else print("B")

# "OR"

c = 8 if a>b else 0
print(c)