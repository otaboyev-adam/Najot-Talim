# d = {"a": 1, "b": 2, "c": 3}
# new = {}
# for key, value in d.items():
#     new[key] = value
# print(new)

# # Eng ko‘p uchragan qiymat
# d = {
#     "Ali": "Toshkent",
#     "Vali": "Samarqand",
#     "Hasan": "Toshkent",
#     "Olim": "Buxoro",
#     "Sardor": "Toshkent"
# }
# new = []
# new1 = {}

# for key, value in d.items():
#     new.append(value)

# for i in set(new):
#     new1[i] = new.count(i)

# print(new1)





# def yigindi(n):
#      if n == 1:
#           return 1
#      elif n % 2 == 0:
#           return (n-1 + yigindi(n-3))
#      else:
#           return (n + yigindi(n-2))
# print(yigindi(5))
