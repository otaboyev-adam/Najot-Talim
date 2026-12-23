# t = (1, 2, 3, 4)
# a = []
# for i in t:
#     if i != 3:
#         a.append(i)
#     elif i == 3:
#         a.append(99)
# print(tuple(a))

# t = (10, 20, 30, 40, 50)
# b = len(t)
# a = []
# for i in range(2, b+1, 2):
#     a.append(t[i])
# print(tuple(a))

# a = {1, 1, 1, 2, 4, 6, 7, 8}
# b = []
# for i in range (min(a), max(a) + 1):
#     if i not in a:
#         b.append(i)
# print(set(b))



# nums = [1, 2, 2, 3, 3, 4, 5, 5, 6]
# b = []
# for i in nums:
#     if nums.count(i) == 1:
#         b.append(i)
# print(set(b))