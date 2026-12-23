######### puzzle 1
name = str(input("Ismingizni kiritng: "))
age = int(input("Yoshingizni kiritng: "))
height = float(input("Bo'yuingiz nechi metr: "))
print(f"Salom {name}, siz {age} yoshdasiz va bo'yingiz {height} metr")
######### puzzle 2
a = float(input("Birinchi son kiriting: "))
b = float(input("Ikkinchi sonni kiring: "))
sum = a + b
difference = a - b
mul = a * b
dev = a / b
print(f"Yig'indi: {sum} \n Ayirma: {difference} \n Ko'paytma: {mul} \n Bo'linma: {dev}")
######### puzzle 3
name = str(input("Ismingizni kiriting: "))
birth_year = int(input("Tug'ilgan yilingizni kiriting: "))
age = 2026 - birth_year
print(f"{name}, Siz {age} yoshdasiz.")