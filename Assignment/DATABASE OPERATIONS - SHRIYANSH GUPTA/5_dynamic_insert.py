import psycopg2

conn = psycopg2.connect(
  host = "localhost",
  database = "Student",
  user = "postgres",
  password = "122005",
  port = "5432"
)

cur = conn.cursor()

Roll = int(input("Enter Your Roll Number:"))
Name = input("Enter Your Name:")
City = input("Enter Your City:")
Marks = int(input("Enter Your Marks:"))

query="""
INSERT INTO Student
(roll_no,name,city,marks)
VALUES(%s,%s,%s,%s)
"""

cur.execute(query,(Roll,Name,City,Marks))

conn.commit()

print("Data Inserted Successfully!!")

cur.close()
conn.close()