# # puzzle 1

# data = [1, 1, 2, 2, 2, 3, 1, 1]
# distinct = []

# for i in data:
#     if  i not in distinct:
#         distinct.append(i)

# print(distinct)

# # puzzle 2

# data = [1, 1, 2, 2, 2, 3, 1, 1]
# data2 = []

# for i in data:
#     if i not in data2:
#         data2.append((i))
#     elif i != data2[-1]:
#         data2.append((i))

# print(data2)


#puzzle 3

data = [3, 5, 2, 4, 1, 6]
data2 = []
l = len(data)-1

for i in range(0,l):
    if data[i] < data[i+1]:
        data2.append(data[i+1])

print(data2)