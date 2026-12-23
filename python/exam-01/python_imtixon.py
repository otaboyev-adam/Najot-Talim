# 1 - puzzle


# a = int(input("BItta son kiriting: "))
# b = 1

# for i in range(1, a+1):
#     b = b * i

# print(b)



# 2 - puzzle


# import json

# with open("imtixon.json", "r", encoding="utf-8") as d:
#     a = json.load(d)

# b = 0
# c = []

# for i in a:
#     if i['score'] > b:
#         b = i['score']

# for j in a:
#     if j['score'] == b:
#         c.append(j['name'])

# print(c)



# 3 - puzzle


# a = [
#     {"name": "Olma", "price": 12000},
#     {"name": "Banan", "price": 8000},
#     {"name": "Anor", "price": 15000},
#     {"name": "Olcha", "price": 10000}
# ]

# b = list(map(lambda x: {'name': x['name'], 'price': x['price'] * 2,}, a))
# print(b)



# 4 - puzzle


a=[1,2,3,4,5,1,2]
target = 5
b = []

for i in range(len(a)):
    for j in range(i + 1, len(a)):
        if a[i] + a[j] == target:
            b.append((a[i], a[j]))
print(b)



# 5 - puzzle


# a = int(input("Bitta son kiriting: "))
# b = 0

# if a >= 0:
#     b = str(a)[:: -1]
# else:
#     b = -int(str(-a)[:: -1])

# print(b)



# 6 - puzzle


# a = 'bananah'
# b = ''
# def function(a):
#     global b
#     for i in range(0, len(a)):
#         if a.count(a[i]) == 1:
#             b += a[i]
#             break

# function(a)
# print(b)



# 7 - puzzle


# class BankAccount:
#     def __init__(self, balance: int):
#         self.balance = balance

#     def deposit(self):
#         a = int(input("Deposit qilmoqchi bo'lgan summangiz: "))
#         if a < 0:
#             print("Deposit manfiy bo'lishi mumkin emas, qaytadan urining!")
#             self.deposit()
#         else:
#             self.balance = a
#             print(f'sizning balansingiz {self.balance}')

#     def withdraw(self):
#         b = int(input("Yechib olmoqchi bo'lgan summangiz: "))
#         if b > self.balance:
#             print("Mablag' yetarli emas, qaytadan urining!")4
#             self.withdraw()
#         else:
#             self.balance = self.balance - b
#             print(f"Mablag' yechildi!, sizning balance ingiz {self.balance}")
    
#     def getbalance(self):
#         print(self.balance)