import psycopg2

conn = psycopg2.connect(
  host = "localhost",
  database = "Student",
  user = "postgres",
  password = "122005",
  port = "5432"
)

cur = conn.cursor()

cur.execute("""
INSERT INTO Student
(roll_no,name,city,marks)
VALUES
(1,'Shriyansh Gupta','Kanpur',80)
""")

conn.commit()

print("Record Inserted Successfully!!")

cur.close()
conn.close()