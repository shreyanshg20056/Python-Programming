import psycopg2

conn = psycopg2.connect(
  host = "localhost",
  database = "Student",
  user = "postgres",
  password = "122005",
  port = "5432"
)

cur = conn.cursor()

cur.execute(
  "SELECT*FROM Student WHERE marks>%s",(75,)
)

rows = cur.fetchall()

print("Students Scoring Above 80:")

for row in rows:
  print(row)

cur.close()
conn.close()