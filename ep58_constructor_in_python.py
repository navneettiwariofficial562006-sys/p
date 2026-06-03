# class Person:
#     name ="Harry"
#     occ='Developer'
      
      
#     def info(self):
#      print(f"{self.name} is a {self.occ}")

# a=Person()
# # print(a.name)
# # or
# # a.info()
# #  if we want to change the name of the a,then
# a.name="Divya"
# a.occ="HR"
# a.info()


# this all can be done using constructors
# constructor is a special method in a class used to create and initialize an object of a class. There are different types of constructors. Constructor is invoked automatically when an object of a class is created.

# A constructor is a unique function that gets called automatically when an object is created of a class. The main purpose of a constructor is to initialize or assign values to the data members of that class. It cannot return any value other than None.

# Syntax of Python Constructor
# def __init__(self):


# __init__ is one of the reserved functions in Python. In Object Oriented Programming, it is known as a constructor.
# ypes of Constructors in Python

# Parameterized Constructor

# Default Constructor

# Parameterized Constructor in Python

# When the constructor accepts arguments along with self, it is known as parameterized constructor.

# These arguments can be used inside the class to assign the values to the data members.

# When the constructor doesn’t accept any arguments from the object and has only one argument, self, inside init() function, it is known as a Default constructor.


class Person:
    
   def  __init__(self,n,o):  
    print("Hey I am a person")
    self.name=n
    self.occ=o
      
   def info(self):
    print(f"{self.name} is a {self.occ}")

a=Person("Harry",'Developer')
b=Person('Divya','HR')
# c=Person()
# c=Person(1,2,3,)
a.info()
b.info()

# print(a.name)
# or
# a.info()
#  if we want to change the name of the a,then
# a.name="Divya"
# a.occ="HR"
# a.info()



