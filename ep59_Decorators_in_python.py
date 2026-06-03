 
def greet(fx):
    def mfx():
     print("Good Morning")
    fx()
    print('Thanks for using this function')
    return mfx
@greet
def hello():
    print('Hello world')

def add (a,b):
    print(a+b)
    
hello()
# or
# greet(hello)() #without using @great above
# Python decorators are a powerful and versatile tool that allow you to modify the behavior of functions and methods. They are a way to extend the functionality of a function or method without modifying its source code.

# A decorator is a function that takes another function as an argument and returns a new function that adds some kind of functionality to the original function. The new function is often referred to as a “decorated” function. The basic syntax for using a decorator is the following:

# Practical use case

# One common use of decorators is to add logging to a function. For example, you could use a decorator to log the arguments and return value of a function each time it is called:

# def log_function_call(func):
#     def wrapper(*args, **kwargs):
#         print(f"Calling {func.__name__} with arguments {args} and {kwargs}")
#         result = func(*args, **kwargs)
#         print(f"{func.__name__} returned {result}")
#         return result
#     return wrapper

# @log_function_call
# def add(a, b):
#     return a + b

# add(2, 3)


# In this example, the log_function_call decorator takes a function as an argument, wraps it in another function that logs information about the call, and then returns the wrapped function. When the original function is called, the logging information is printed to the console.

# Right-side code (main.py):
# def greet(fx):
#     def mfx(*args, **kwargs):
#         print("Good Morning")
#         fx(*args, **kwargs)
#         print("Thanks for using this function")
#     return mfx

# @greet
# def hello():
#     print("Hello world")

# @greet
# def add(a, b):
#     print(a + b)

# # greet(hello)()
# hello()
# greet(add)(1, 2)

# Right-side console output:
# Good Morning
# Hello world
# Thanks for using this function
# Good Morning
# 3
# Thanks for using this function



def greet(fx):
    def mfx(*args,**kwargs):
     print("Good Morning")
     fx(*args,**kwargs)
    print('Thanks for using this function')
    return mfx
@greet
def hello():
    print('Hello world')

def add (a,b):
    print(a+b)
    
hello()
# or
# greet(hello)() #without using @great above

greet(add)(1,2)