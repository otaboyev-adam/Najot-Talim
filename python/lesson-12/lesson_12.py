import json
import os
import psycopg2

with open('lesson_12_homework.json', 'r', encoding='utf-8') as file1:
    data = json.load(file1)

conn = psycopg2.connect(
     host = 'localhost',
     database = 'lesson_12_homework',
     user = 'postgres',
     password = os.getenv('PGPASSWORD', 'your_password')
)

cur = conn.cursor()

for record in data:
    cur.execute(
        "INSERT INTO Employee"
        "(ID, First_name, Last_name, Email, Department, Salary) VALUES (%s, %s, %s, %s, %s, %s) ON CONFLICT (ID) DO NOTHING",
        (record['id'], record['first_name'], record['last_name'], record['email'], record['department'], record['salary'])

    )

conn.commit()
cur.close()
conn.close()



# cur.execute("SELECT * FROM Employee;")
# rows = cur.fetchall()
# for row in rows:
#     print(row)