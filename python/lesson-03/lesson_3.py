# for i in range(6, 0, -1):
#     print(i * " " + (7 - i) * "*" + (6 - i) * "*")


nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
juft = []
for i in nums:
    if i % 2 == 0:
        juft.append(i)
print(juft)