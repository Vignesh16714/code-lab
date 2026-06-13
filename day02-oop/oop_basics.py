# ============================================
# DAY 2 — OOP Basics
# ============================================

# 1. CLASS & OBJECT
class Person:
    def __init__(self, name, age):   # constructor
        self.name = name             # instance variable
        self.age = age

    def introduce(self):
        return f"Hi, I am {self.name} and I am {self.age} years old."

p1 = Person("Vignesh", 21)
p2 = Person("Noor", 20)
print(p1.introduce())
print(p2.introduce())

# 2. ENCAPSULATION — private variables
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance     # private — can't access directly outside

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return f"✅ Deposited ₹{amount}. New balance: ₹{self.__balance}"
        return "❌ Invalid amount!"

    def withdraw(self, amount):
        if amount > self.__balance:
            return "❌ Insufficient funds!"
        if amount <= 0:
            return "❌ Invalid amount!"
        self.__balance -= amount
        return f"✅ Withdrawn ₹{amount}. New balance: ₹{self.__balance}"

    def get_balance(self):
        return f"💰 Balance: ₹{self.__balance}"

acc = BankAccount("Vignesh", 1000)
print(acc.deposit(500))
print(acc.withdraw(200))
print(acc.get_balance())
print(acc.withdraw(5000))   # should fail

# 3. INHERITANCE
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

class Dog(Animal):             # Dog inherits from Animal
    def speak(self):           # override parent method
        return f"{self.name} says Woof!"

class Cat(Animal):
    def speak(self):
        return f"{self.name} says Meow!"

d = Dog("Bruno")
c = Cat("Whiskers")
print(d.speak())
print(c.speak())

# 4. EXCEPTION HANDLING
def divide(a, b):
    try:
        result = a / b
        return f"Result: {result}"
    except ZeroDivisionError:
        return "❌ Cannot divide by zero!"
    except TypeError:
        return "❌ Invalid input type!"
    finally:
        print("divide() function executed.")

print(divide(10, 2))
print(divide(10, 0))
print(divide(10, "a"))