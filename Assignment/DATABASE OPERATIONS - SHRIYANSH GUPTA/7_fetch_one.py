import psycopg2

conn = psycopg2.connect(
  host = "localhost",
  database = "Student",
  user = "postgres",
  password = "122005",
  port = "5432"
)

cur = conn.cursor()

cur.execute("SELECT*FROM Student")

row = cur.fetchone()

print("First Student Record:")
print(row)

cur.close()
conn.close()