import json

with open("lesson_9.json", "r", encoding="utf-8") as d:
    a = json.load(d)




v = 0
for i in a['employees']:
    if i['position'] == "Analyst":
        v = v + 1

print(v)





new = []
for i in a['employees']:
    new.append(i['position'])

print(set(new))







new1 = []

for i in a['employees']:
    for j in i['name']:
        if j[0] == 'A':
            new1.append(i['name'])

print(new1)



with open('data.json', 'r') as file:
     data = json.load(file)

data['skills'].append('Java')

with open('data.json', 'w') as file:
     json.dump(data, file, indent=4)
