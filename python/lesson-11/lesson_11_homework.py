# 1 - puzzle


# sonlar = [3, 7, 2, 9, 12, 5, 18, 4]

# def more5(x):
#     return x > 5

# result = list(map(lambda x: x ** 3, filter(more5, sonlar)))
# print(result)



# 2 - puzzle


# sonlar = [10, 15, 20, 25, 30, 35, 40]

# def devide5(x):
#     return x % 5 == 0 and x * 2 <= 50

# result1 = list(map(lambda x: x * 2, filter(devide5, sonlar)))
# print(result1)



# 3 - puzzle


sonlar = [4, 9, 16, 25, 36, 49, 64, 65]

def check(x):
    return (x ** (1/2)) % 1 == 0

result2 = list(map(lambda x: int(x ** (1/2)), filter(check, sonlar)))
ans:str = ""
for i in result2:
    ans += str(i) + " "

print(ans)



# 4 - puzzle


sozlar = ["python", "sql", "data", "ai", "analysis", "ml"]

def transform(x):
    return len(x) > 3

result3 = list(map(lambda x: (x.upper())[:-1],filter(transform, sozlar)))
print(result3)










