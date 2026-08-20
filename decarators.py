# def login(func):
#     def inner():
#         un=input("Enter username:")
#         psd=input("Password:")
#         if un=="Bala" and psd=="123":
#             func()
#         else:
#             print("invalid credit")
#     return inner
# @login
# def display():
#     print("valid profile")
# display()

# def greeting(func):
#     def inner(name):
#         print("class topper")
#         func(name)
#         print("Bye tata see you ")
#     return inner
# @greeting
# def great(name):
#     print(f"hello {name}")
# great("balaji")

# def guidelines(func):
#     def inner(*args,**kwargs):
#         print("follow the  given instructions")
#         print("report the exam center before 30 minutes")
#         func(*args,**kwargs)
#         print("all the best\n")
#     return inner
# @guidelines
# def exam(name):
#     print(f"Exam started {name} start writing")
# @guidelines
# def login(us,pfd):
#     print(f"{us} login succesfully start exam")
# exam("balaji")
# exam(name="dinesh")
#
# login("balaji","12345")

# def upper(func):
#     def inner(name):
#         # st=func(name)
#         # return st.upper()
#         return func(name).upper()
#     return inner
# @upper
# def greet(name):
#     return f"Hello {name}"
# print(greet("mani"))
# print(greet("pavan"))

# users={"balaji":"balaji-IPS", "mani":"mani-12","pavan":"cm-pavan"}
#
# def verification(func):
#     def inner():
#         un=input("Enter username: ")
#         p=input("Enter password: ")
#         if un and users.keys():
#             if users[un]==p:
#                 func()
#             else:
#                 print("invalid")
#         else:
#             print("Invalid information")
#     return inner
# @verification
# def login():
#     print("login successful")
# login()

# def valid(func):
#     def inner(psd):
#         if len(psd)>8:
#             sc=r"!@#$%^&*()_=+-~[];"
#             s=list(filter(lambda x: x in sc,psd))
#             n=list(filter(lambda x: x.isdigit(),psd))
#             uc=list(filter(lambda x:x.isupper(),psd))
#             lc=list(filter(lambda x:x.islower(),psd))
#             if len(s)>=1 and len(n)>=1 and len(uc)>=1 and len(lc)>=1:
#                 return func(psd)
#         else:
#             print(psd,"Invalid password!")
#     return inner
# @valid
# def great(psd):
#     print(psd,"Password is valid")
# great("Sbala@1234")

# details={"userName":"balajimp","password":"Balaji@123"}
# def check(func):
#     def register(us,psd):
#         global d
#         if us not in d.keys():
#             if valid(psd):
#                 func(us,psd)
#             else:
#                 print("Invalid password")
#         else:
#             print("Username drduce exited:")
#  import funtools
# def tim(delay=3):
#     def dec(fn):
#         @functools.wraps(fn)
#         def indec(*args, **kwargs):
#             print(f"Just adding {delay}sec Delay to start the function")
#             print(f"Address inside Decorator : {fn}")
#             time.sleep(delay)
#             result = fn(*args, **kwargs)
#             print("Execution Completed")
#             return result
#         print(f"Address fn: {fn}")
#         print(f"Address indec : {indec}")
#         return indec
#     return dec
#
# k = int(input("Enter Delay : "))
# @tim(k)
# def add(a,b,c):
#     return a+b+c
# print(f"Address add : {add}")
# print(add(10,15,25))
# print(add.__doc__)
# del k


# **basic level code**

# q2
# def my_decorator(func):
#     def wrapper():
#         print("Function is starting")
#         func()
#         print("Function is done")
#     return wrapper
# @my_decorator
# def greet():
#     print("Hello!")
# greet()

# q3
# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         print("Function is starting")
#         result = func(*args, **kwargs)
#         print("Function is done")
#         return result
#     return wrapper
# @my_decorator
# def add(a, b):
#     return a + b
# print(add(3, 5))

# q4
# def my_decorator(func):
#     def wrapper(*args, **kwargs):
#         return func(*args, **kwargs)
#     return wrapper
# @my_decorator
# def greet():
#     """Says hello"""
#     print("Hello!")
# print(greet.__name__)
# print(greet.__doc__)

# **medium level codes**
# q1
# import functools
# def validate_positive(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         for arg in args:
#             if arg < 0:
#                 print(f"Error: negative argument {arg} not allowed")
#                 return None
#         return func(*args, **kwargs)
#     return wrapper
#
# @validate_positive
# def multiply(a, b):
#     return a * b
# print(multiply(3, 4))
# print(multiply(-2, 5))

# q3
# import functools
# def count_calls(func):
#     @functools.wraps(func)
#     def wrapper(*args, **kwargs):
#         wrapper.calls += 1
#         print(f"{func.__name__} has been called {wrapper.calls} time(s)")
#         return func(*args, **kwargs)
#     wrapper.calls = 0
#     return wrapper
#
# @count_calls
# def greet():
#     print("Hello!")
# greet()
# greet()
# greet()

# q4
# def my_decorator():
#     def actual_decorator(func):
#         def wrapper(*args, **kwargs):
#             return func(*args, **kwargs)
#         return wrapper
#     return actual_decorator
#
# @my_decorator()
# def greet():
#     print("Hi")
# greet()