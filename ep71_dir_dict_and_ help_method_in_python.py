# dir(), dict, and help() methods in python

# We must look into dir(), 
# __dict__, and help() attributes/methods in python. 
# They make it easy for us to understand how classes 
# resolve various functions and execute code.
# In Python, there are three built-in functions 
# are commonly used to get information about 
# objects: dir(), dict, and help(). Let’s take
# a look at each of them:


# dir()
# The dir() function returns a list of all the attributes and methods (including dunder methods) available for an object. It is a useful tool for discovering what you can do with an object.

# x=[1,2,3]
# print(dir(x))
# print(x.__add__)


# x=(1,2,3)
# print(dir(x))
# print(x.__add__)


# __dict__
# The __dict__ attribute returns a dictionary representation of an object's attributes. It is a useful tool for introspection.

# class Person:
#     def __init__(self,name,age):
#      self.name =name
#      self.age =age
#      self.version =1
   
# p=Person("Jhon",30)  
# print(p.__dict__)

# help
# The help() function is used to get help documentation for an object, including a description of its attributes and methods
class Person:
    def __init__(self,name,age):
     self.name =name
     self.age =age
     self.version =1
   
p=Person("Jhon",30)  
# print(p.__dict__)

print(help(Person))
