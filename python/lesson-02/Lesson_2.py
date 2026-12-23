age = int(input("Yoshingizni kiriting: "))
status = str(input("Talabamisiz (yes/no): "))
sum = float(input("Xarid summangiz: "))
if age > 60:
    print(f"Sizga 30'%' chegirma \n {sum * 0.7} to'laysiz")
elif status == "yes" and age < 25:
    print(f"Sizga 20'%' chegirma \n {sum * 0.8} to'laysiz")
elif sum > 1000000:
    print(f"Sizga 15'%' chegirma \n {sum * 0.75} to'laysiz")
else:
    print(f"Sizga vapshe chegirma yo'q. \n {sum} to'laysiz")

score = float(input("Nechi ball to'pladi: "))
attendance = int(input("Davomat foizini kiriting: "))
if score >= 90 and attendance >= 90:
    print("Grant")
elif score >= 60 and attendance >= 75:
    print("O'tdi")
elif score >= 60 and attendance < 75:
    print("Qayta topshirish")
else:
    print("Yiqildi")

tries = int(input("PIN urinishlar soni: "))
abroaduse = str(input("Xorijda ishlatildimi (yes/no): "))
sms = str(input("SMS tasdiq kelimi (yes/no): "))
if tries > 3 or abroaduse == "yes" and sms == "no":
    print("Karta blocklandi")
else:
    print("Karta faol")


secret = 8
guess = int(input("Tahminingizdagi sonni kiriting: "))
while guess != secret:
    guess = int(input("Qaytadan urinib ko'ring: "))
print("Xush kelibsiz!")