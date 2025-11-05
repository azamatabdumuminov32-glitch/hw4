# class Animal: 
#     def __init__(self, name, species, age):
#         self.name = name
#         self.species = species 
#         self.age = age 
    
#     def make_sound(self):
#         return "Животное издаёт звук"
    
#     def __str__(self):
#         return f"{self.name} {self.species} {self.age}"
        

# animel = Animal("wulf", "seriy", 3)
# print(animel)


# class Animal:
#     def __init__(self, name, species, age):
#         self.name = name
#         self.species = species
#         self.age = age
    
#     def make_sound(self):
#         return "Животное издаёт звук"
    
#     def __str__(self):
#         return f"{self.name} ({self.species}): {self.make_sound()}"


# class Lion(Animal):
#     def make_sound(self):
#         return "Рррр!"


# class Parrot(Animal):
#     def make_sound(self):
#         return "Привет!"


# simba = Lion("Симба", "лев", 5)
# kesha = Parrot("Кеша", "попугай", 3)

# print(simba)
# print(kesha)





# class BankAccount:
#     def __init__(self, balance):
#         self.__balance = balance
    
#     def deposit(self, amount):
#         self.__balance += amount
    
#     def withdraw(self, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount
#         else:
#             print("Недостаточно средств")
    
#     def get_balance(self):
#         return self.__balance


# class SavingsAccount(BankAccount):
#     def withdraw(self, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount


# class CreditAccount(BankAccount):
#     def withdraw(self, amount):
#         if self.__balance >= amount:
#             self.__balance -= amount

# bank_account = BankAccount(1000)
# savings_account = SavingsAccount(1000)
# credit_account = CreditAccount(1000)

# print(bank_account.get_balance())
# print(savings_account.get_balance())
# print(credit_account.get_balance())






# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"Имя: {self.name}, Возраст: {self.age}"


# class Employee:
#     def __init__(self, position, salary):
#         self.position = position
#         self.salary = int(salary)

#     @staticmethod
#     def tax(salary):
#         return salary * 0.1


# class Manager(Person, Employee):
#     def __init__(self, name, age, position, salary):
#         Person.__init__(self, name, age)
#         Employee.__init__(self, position, salary)

#     def get_info(self):
#         return (
#             f"{self}, Должность: {self.position}, "
#             f"Зарплата: {self.salary}, Налог: {self.tax(self.salary)}"
#         )

#     @classmethod
#     def from_string(cls, data):
#         name, age, position, salary = data.split(",")
#         return cls(name, int(age), position, int(salary))


# info = Manager.from_string("Алия,30,Team Lead,90000")
# print(info.get_info())




# class Person:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"Имя: {self.name}, Возраст: {self.age}"


# class Employee:
#     def __init__(self, position, salary):
#         self.position = position
#         self.salary = int(salary)

#     @staticmethod
#     def tax(salary):
#         return salary * 0.1


# class Manager(Person, Employee):
#     def __init__(self, name, age, position, salary):
#         Person.__init__(self, name, age)
#         Employee.__init__(self, position, salary)

#     def get_info(self):
#         return (
#             f"{self}, Должность: {self.position}, "
#             f"Зарплата: {self.salary}, Налог: {self.tax(self.salary)}"
#         )

#     @classmethod
#     def from_string(cls, data):
#         name, age, position, salary = data.split(",")
#         return cls(name, int(age), position, int(salary))


# info = Manager.from_string("Алия,30,Team Lead,90000")
# print(info.get_info())
