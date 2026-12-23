class Dataset:
    def __init__(self, sonlar: list):
        self.list = sonlar

    def show_max(self):
        print(f"Sizning listingizdagi eng katta son {max(self.list)}")

    def show_min(self):
        print(f"Sizning listingizdagi eng kichik son {min(self.list)}")

    def show_avg(self):
        a = 0
        for i in self.list:
            a = a + i
        b = a / len(self.list)
        print(f"Sizning listingizdagi o'rtachasi {b}")

nums = Dataset([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

nums.show_avg()



# ## Inheritance (meros)
# class Employee:
#      def __init__(self, name, age, salary):
#           self.name = name
#           self.age = age
#           self.salary = salary

#      def info(self):
#           print(f"Men {self.name}man, yoshim {self.age} da, va maoshim {self.salary} USD")
     
# class Manager(Employee):
#      def __init__(self, name, age, salary, teamsize):
#           super().__init__(name, age, salary)
#           self.teamsize = teamsize

#      def manage(self):
#           print(f"Men {self.name}, yoshim {self.age} da, maushim {self.salary} USD va jamoamda {self.teamsize} ta odam bor.")
          
#  # ? - Employee degan parent class va Manager degan child class yaratishingiz kerak
#  # Employee: parametr: (name, age, salary); medot: info
#  # Manager: parametr: (name, age, salary, team_size); medot: manage

# manager1 = Manager('Ali', 45, 3000, 7)
# manager1.info()


















# s = []
# with open("new.txt", 'r') as new:
#     for i in new:
#         s.append(i)
#     for j in s:
#         f = 0
#         f = s.count(j)
# print(f)