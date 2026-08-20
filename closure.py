# def multiply(x):
#     def inner(y):
#         return x*y
#     return inner
# double=multiply(2);triple=multiply(5);
# print(double(10))
# print(triple(20))

#/1
# def electricity(rate_per_unit):
#     def bill(units):
#         total=rate_per_unit*units
#         print("Total electriciy bill:",total)
#     return bill
# rate=electricity(9)
# rate(120)

#/2
# def salary(bouns):
#     def employees(salary):
#         total=bouns+salary
#         print("Total salary:",total)
#     return employees
# s=salary(5000)
# s(20000)
#
#
#/10
# def counter():
#     count=0
#     def inner():
#         nonlocal count
#         count+=1
#         print(f"{count}")
#     return inner
# l=counter()
# l()
# l()
l()
# l()
# l()

# def discount(percent):
#     def apply(price):
#         total = price - (price * percent / 100)
#         print("Final price after discount:", total)
#     return apply
# s=discount(10)
# s(500)

# /4
# def bank_account(balance):
#     def withdraw(amount):
#         total = balance - amount
#         print("Remaining balance:", total)
#     return withdraw
# e=bank_account(500)
# e(200)

# /5
# def movie(movie_name):
#     def book(person_name):
#         print(person_name, "booked a ticket for", movie_name)
#     return book
# s=movie("orange")
# s("ram")

# /6
# def multiplier(number):
#     def multiply(other_number):
#         total= number * other_number
#         print("Multiplier:",total)
#     return multiply
# a=multiplier(5)
# a(6)

# /7
# def restaurant(food_item):
#     def order(quantity):
#         print("Order:", quantity, food_item)
#     return order
# o=restaurant("pizza")
# o(5)

# /8
# def create_password(password):
#     def check(other_password):
#         if password == other_password:
#             print("Access Granted")
#         else:
#             print("Access Denied")
#     return check
# a=create_password("Sbalaji12")
# a("Sbalaji@12")

# /9
# def shopping_cart(item_name):
#     def cart(quantity, price):
#         total = quantity * price
#         print("Item:", item_name, "Quantity:", quantity, "Total price:", total)
#     return cart
# a=shopping_cart("redbook")
# a(3,200)