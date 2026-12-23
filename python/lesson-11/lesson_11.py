# # 1 - puzzle


words = ['python', 'data', 'analysis', 'sql']

def upper_count(x):
    return (f'{x.upper()} - {len(x)}')

words2 = list(map(upper_count, words))
print(words2)


words3 = list(map(lambda x: (f'{x.upper()} - {len(x)}'), words))
print(words3)





# # 2 - puzzle

names = ['Ali', 'Vali', 'Sami']
scores= [80, 90, 70]

def merge(x, y):
    return (f"{x} - {y}")

result = list(map(merge, names, scores))
print(result)


result1 = list(map(lambda x, y: (f"{x} - {y}"), names, scores))
print(result1)




# # 3 - puzzle

numbers = [[1, 2], [3, 4], [5, 6]]

def sum1(x):
    return sum(x)

result2 = list(map(sum1, numbers))
print(result2)


result3 = list(map(lambda x: sum(x), numbers))
print(result3)




# 4 - puzzle

numbers = [-9, -3, 0, 3, 6, 10, 15, 22]

def musbat(x):
    return x % 3 == 0 and x > 0

result4 = list(filter(musbat, numbers))
print(result4)


# 5 - puzzle

words = ['apple', 'banana', 'avacado', 'cherry', 'apricot']

def fusk(x):
    return len(x) > 6 and x[0].lower() == 'a'

result5 = list(filter(fusk, words))
print(result5)



# 6 - puzzle


students = [
   {"name": "Ali", "score": 78},
   {"name": "Vali", "score": 92},
   {"name": "Sami", "score": 65},
   {"name": "Zafar", "score": 88}
]

def function(x):
    return x['score'] > 80
    
result6 = list(filter(function, students))
print(result6)



# 7 - puzzle


numbers = [1, 2, 3, 4, 5, 6]

def function1(x):
    if x % 2 == 0:
        return x * 10
    
result7 = list(map(function1, filter(function1, numbers)))
print(result7)



# 8 - puzzle


numbers = [[1, 2], [5, 10], [3, 4], [7, 9]]

def function2(x):
    if sum(x) > 10:
        return x
    
result