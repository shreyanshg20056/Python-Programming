import psycopg2

conn = psycopg2.connect(
  host = "localhost",
  database = "Student",
  user = "postgres",
  password = "122005",
  port = "5432"
)

cur = conn.cursor()

cur.execute("TRUNCATE TABLE Student")

conn.commit()

print("All Records Deleted Successfully!!")

cur.close()
conn.close()