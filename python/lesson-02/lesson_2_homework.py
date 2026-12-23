# puzzle 1


password = "admin"
attempt = 0
while attempt < 3:
    entered = input("Parolingizni kiritng: ")
    if entered == password:
        print("Xush kelibsiz!")
        break
    else:
        print("Parol xato kiritildi, qaytadan urining: ")
        attempt = attempt + 1
    if attempt == 3:
        print("Karta blocklandi")


# puzzle 2


a = 0
while a == a:
    entered = int(input("Bitta son kiriting: "))
    if entered >= 0:
        a = a + entered
    else:
        print(f" Xato raqam kiritildi. {a}")
        break

# puzzle 3

balance = 1000000
while balance > 0:
    withdrawal = int(input("yechmoqchi bo'lgan summangizni kiriting: "))
    if withdrawal <= balance:
        balance = balance - withdrawal
        print(f"hisobda qolgan summa: {balance}")
    else:
        print("Xato summa")
    if balance == 0:
        print("Hisobingizda mablag' tugadi.")
        break