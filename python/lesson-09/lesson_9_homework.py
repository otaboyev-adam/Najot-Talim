import json

with open('result.json', 'r', encoding='utf-8') as january:
    a = json.load(january)

b = str()

for i in a['messages']:
    if i.get('from') == 'Adhambek Otaboyev' and i.get('text') != '':
        b = b + str(i.get('text'))+"\n"

# print(b)

with open('lesson_9_homework.txt', 'w', encoding='utf-8') as txt:
    txt.write(b)