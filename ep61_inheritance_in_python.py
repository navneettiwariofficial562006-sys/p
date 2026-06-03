# class Employee:
#    def __init__(self,name,id):
#       self.name=name
#       self.id=id
      
#    def showDetails(self):
#       print(f"The name of Employee:{self.id} is {self.name}")
   
   
# e1=Employee("Rohan Das",400)
# e1.showDetails()
# e2=Employee("Harry",4100)
# e2.showDetails()



class Employee:
   def __init__(self,name,id):
      self.name=name
      self.id=id
      
   def showDetails(self):
      print(f"The name of Employee:{self.id} is {self.name}")
   
class Programmer(Employee):
   def showLanguage(self):
      print("The default langauge is Python")
   
e1=Employee("Rohan Das",400)
e1.showDetails()
e2=Programmer("Harry",4100)
# e2=Employee("Harry",4100)
e2.showDetails()
e2.showLanguage()




# eft Section (Tutorial Panel)

# Inheritance in python
# When a class derives from another class. The child class will inherit all the public and protected properties and methods from the parent class. In addition, it can have its own properties and methods, this is called as inheritance.

# Python Inheritance Syntax

# class BaseClass:
#     Body of base class
# class DerivedClass(BaseClass):
#     Body of derived class


# Derived class inherits features from the base class where new features can be added to it.
# This results in reusability of code.

# Types of inheritance:

# Single inheritance

# Multiple inheritance

# Multilevel inheritance

# Hierarchical inheritance

# Hybrid inheritance

# Next page
# We have explained each type of inheritance with examples in our Python tutorials

# Middle Section (Code Editor)
# class Employee:
#     def __init__(self, name, id):
#         self.name = name
#         self.id = id

#     def showDetails(self):
#         print(f"The name of Employee: {self.id} is {self.name}")

# class Programmer(Employee):
#     def showLanguage(self):
#         print("The default language is Python")

# Right Section (Console Output)
# The name of Employee: 400 is Rohan Das
# The name of Employee: 410 is Harry
# The default language is Python

# Bottom (YouTube Overlay)

# Master Data Science with Harry
# Sponsored - codewithharry.com
# Visit site