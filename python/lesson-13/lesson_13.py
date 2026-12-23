import json
import os
import psycopg2



with open('result.json', 'r', encoding='utf-8') as file1:
    data = json.load(file1)

conn = psycopg2.connect(
    host = 'localhost',
    database = 'lesson_12_homework',
    user = 'postgres',
    password = os.getenv('PGPASSWORD', 'your_password')
)

cur = conn.cursor()

# for msg in data["messages"]:
    # print(msg.get('text'))
# for msg in data["messages"]:
#     if msg["from"] not in ["Najot Ta'lim, Chilonzor filiali", "Saydullayev Teacher", "Najot Ta'lim Bot"]:
#         cur.execute('''
#             INSERT INTO yanvar (id, name, message)
#             VALUES (%s, %s, %s)''',
#             (msg['id'], msg['from'], str(msg['text']))
#         )


for msg in data["messages"]:
        if msg.get("from") not in ["Najot Ta'lim, Chilonzor filiali", "Saydullayev Teacher", "Najot Ta'lim Bot", "Chilonzor | Admin"] and msg.get("text") != '' and msg.get("from") is not None:
            cur.execute('''
                INSERT INTO yanvar (id, name, message)
                VALUES (%s, %s, %s)
            ''',
            (msg.get('id'), msg.get('from'), str(msg.get('text'))))

conn.commit()
conn.close()
cur.close()