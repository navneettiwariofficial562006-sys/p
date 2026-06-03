# class Employee:
#   company = "Apple"
#   def show(self):
#       print(f"The name is {self.name} and company is {self.company}")
      
#   def changeCompany(cls,newCompany):
#    cls.company = newCompany
          
# e1 = Employee ()
# e1.name = "Harry"
# e1.show()
# e1.changeCompany("Tesla")
# e1.show()
# print(Employee.company)



class Employee:
  company = "Apple"
  def show(self):
      print(f"The name is {self.name} and company is {self.company}")
      
  @classmethod
  def changeCompany(cls,newCompany):
   cls.company = newCompany
          
e1 = Employee ()
e1.name = "Harry"
e1.show()
e1.changeCompany("Tesla")
e1.show()
print(Employee.company)



# Left Panel (Tutorial Text)
# Why Use Python Class Methods?

# Class methods are useful in several situations. For example, you might want to create a method that modifies the class itself rather than its instances in a specific way. You could define a class method that changes a class variable that is shared among all instances of your class. This can be useful if you want to create instance factories or alternate constructors for your class.
# Class methods can also be useful if you want to create class-level utilities that are still logically related to the class.

# How to Use Python Class Methods

# To define a class method, you simply use the @classmethod decorator before the method definition.
# The first argument to the method should be cls, which refers to the class itself. Here is an example of how to define a class method:

# @classmethod
# def method_name(cls, argument1, argument2, ...):
#     # method body