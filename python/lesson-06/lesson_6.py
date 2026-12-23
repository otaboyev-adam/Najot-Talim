# a = int(input("Bo'linuvchini kiriting: "))
# b = int(input("Bo'luvchini kiriting: "))

# def devision(a, b):
#     try:
#         if type(a) != int or type(b) != int:
#             raise ValueError ("Faqat son kiritishingiz mumkin!")
#         if b == 0:
#             raise ValueError ("Bo'luvchi 0 ga teng bo'la  omaydi!")
#         print(a/b)
#     except ValueError as e:
#         print(e)
# devision(a, b)




# def index():

#     a = [10, 20, 30, 40, 50]
#     b = int(input("Indexni kiriting: "))

#     try:
#         if b < 0:
#             raise ValueError("Musbat index kiriting")
#         print(a[b])
#     except IndexError:
#         print("bunday index mavjud emas.")
#     except TypeError:
#         print("Index son bo'lishi kerak.")
#     except ValueError as v:
#         print(v)

# index()




while True:
    try:
        a = int(input("Bitta musbat son kiriting: "))

        if a < 0:
            raise TypeError("Musbat son kiriting")
        else:
            print("Rahmat")
            break
    except ValueError:
        print("Son kiriting:")
    except TypeError as v:
        print(v)