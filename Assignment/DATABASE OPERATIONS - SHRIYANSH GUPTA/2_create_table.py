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
CREATE TABLE IF NOT EXISTS Student(
  roll_no INTEGER PRIMARY KEY,
  name VARCHAR(50),
  city VARCHAR(50),
  marks INTEGER
  )
""")

conn.commit()

print("Table Created Successfully!!")

cur.close()
conn.close()