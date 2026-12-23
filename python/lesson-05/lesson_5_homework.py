# puzzle 1
# def main():
#     a = int(input("Bitta son kiriting: "))
#     t = str()

    
#     if a % 3 == 0 :
#         t = t + "Fizz"
#     if a % 5 == 0:
#         t = t + "Buzz"
#     if a % 3 != 0 and a % 5 != 0:
#         t = "Bu son ikkalasigayam bo'linmaydi."
#     return t
# h = main()
# print(h)






# puzzle 2

# nums = [int(i) for i in input("Sonlaringizni kiriting: ").split()]
# pusta = 0

# for i in nums:
#     if i % 2 == 0:
#         pusta = pusta + 1

# print(pusta)


# puzzle 3

# n = int(input("Bitta son kiriting: "))
# new = 0

# for i in range (1, n+1):
#     if i < 10:
#         new = new + 1
# print(f"{n} gacha {new} ta bir raqamli son bor.")

# puzzle 4

t = (1, 2, (3, (4,( 5)), 8))
arr = []

def main(tpl):
    global arr
    for i in tpl:
        if type(i) == tuple:
            main(i)
        else:
            arr.append(i)

main(t)

print("list:", arr)
print("Yig'indisi:", sum(arr))