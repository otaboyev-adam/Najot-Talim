# puzzle 1 

# nums = []
# count = 0

# for i in range(1, 11):
#     a = int(input("Son kiriting: "))
#     nums.append(a)

# for b in nums:
#     if nums.count(b) == 1:
#         count = count + 1
# print(f"Kiritilgan sonlar: {nums}")
# print(f"Faqat bir marta uhcragan sonlar soni: {count}")





# puzzle 2

# a = {"Ali", "Vali", "Hasan", "Olim"}
# b = {"Vali", "Hasan", "Sardor"}
# c = {"Hasan", "Olim", "Jasmin"}
# all = []

# for i in a:
#     if i not in b and c:
#         all.append(i)
# for j in b:
#     if j not in a and c:
#         all.append(j)
# for k in c:
#     if k not in a and b:
#         all.append(k)

# print(f"Faqat bitta guruxda bo'lgan o'quvchilar: {all}")





# #puzzle 3

# t = (4, 1, 7, 3)
# max = max(t)
# min = min(t)
# new = []

# for i in t:
#     if i == max:
#         new.append(min)
#     elif i == min:
#         new.append(max)
#     else:
#         new.append(i)


# print(tuple(new))




# # puzzle 4

# t = (10, 20, 30, 20, 40, 20)
# last_index = 0
# len = len(t)

# for i in range(0, len):
#     if t[i] == 20:
#         last_index = i

# print(last_index)