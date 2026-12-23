# puzzle 1

a = ["A", "B", "A", "A", "C", "B", "B", "B"]
mx = 0
b = str()

for i in range(0,len(a)):
    if a.count(a[i]) > mx:
        mx = a.count(a[i])
        b = a[i]

print(b)


# puzzle 2

a = ["alla", "olma", "non"]
c = []
mx = 0

for i in a:
    b = str()
    for j in range(-1, -len(i)-1, -1):
        b = b + i[j]
    if i == b:
        c.append(i)
print("Bu listda", len(c), "ta palindrome so'z bor.")


# puzzle 3

a = [1, 2, 2, 3, 4, 1, 2, 3]
b = []

for i in range(0, len(a)-2, 1):
    if a[i] + 1 == a[i + 1] and a[i + 1] + 1 == a[i + 2]:
        b.append(a[i])
        b.append(a[i + 1])
        b.append(a[i + 2])
        break
    else:
        b.append(a[0])
print(b)


# puzzle 4

a = ["alla", "olma", "non"]
c = {}
mx = 0
longest = str()

for i in a:
    b = str()
    for j in range(-1, -len(i)-1, -1):
        b = b + i[j]
    if i == b:
        c[i] = len(i)
        if len(i) > mx:
            mx = len(i)
            longest = i

print(f"Eng uzun so'z: {longest}")


# puzzle 5

def tub(a):

    devisors = 0

    for i in range(2, a):
        if a % i == 0:
            devisors = devisors + 1
    if devisors == 0:
        print(True, "Bu son tub son.")
    else:
        print(False, "Bu son tub son emas.")

tub(121)