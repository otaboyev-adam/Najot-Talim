# 1-savol

balance = 100000

while True:
    try:
        withdrawal = int(input("Yechib olmoqchi bo'lgan summangizni kiriting: "))
        if withdrawal < 0:
            raise TypeError("Noto'g'ri summa kiritdingiz.")
        elif withdrawal > balance:
            raise IndexError("Mablag' yetarli emas.")
        elif balance == 0:
            print("Mablag' tugadi.")
            break
        else:
            print("Pul yechildi! ")
            balance = balance - withdrawal
    except ValueError:
        print("Son kiriting.")
    except TypeError as v:
        print(v)
    except IndexError as d:
        print(d)




# 2-savol

def juftoq():
    while True:
        try:
            a = int(input("Bitta son kiriting: "))
            if a % 2 == 0:
                print("Juft son.")
                break
            else:
                print("Toq son.")
                break
        except ValueError:
            print("Son kiriting.")

juftoq()




# 3 - savol

def password():
    while True:
        try:
            psw = input("Parol kiriting: ")
            if len(psw) < 8:
                raise IndexError("Xato")
            else:
                print("Parol qabul qilindi.")
                break
        except IndexError as v:
            print(v)
password()




# 4-savol

def sum():
    while True:
        try:
            sum = 0
            nums = [int(i) for i in input("Sonlaringizni vergul bilan kiriting: ").split(",")]
            for i in nums:
                sum = sum + i
            print(sum)
            break
        except ValueError:
            print("Faqat sonlar kiriting!")
sum()

















# topshiriqlar:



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