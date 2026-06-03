# class Employee:
#    def __init__(self,name):
#      self.name = name
#      self.raise_amount=0.02
#    def showDetails(self):
#       print(f"The name of the Employee is {self.name}")

# emp1=Employee("Harry")
# emp1.showDetails()
# # or
# # Employee.showDetails(emp1)


        
# class Employee:
#    def __init__(self,name):
#      self.name = name
#      self.raise_amount=0.02
#    def showDetails(self):
#       print(f"The name of the Employee is {self.name} and the raise amount is {self.raise_amount}")

# emp1=Employee("Harry")
# emp1.raise_amount=0.3
# emp1.showDetails()
# # or
# # Employee.showDetails(emp1)
# emp2=Employee("Rohan")
# emp2.showDetails()
        
        
        
# class Employee:
#    companyName ="Apple"
#    def __init__(self,name):
#      self.name = name
#      self.raise_amount=0.02
#    def showDetails(self):
#       print(f"The name of the Employee is {self.name} and the raise amount {self.companyName} is {self.raise_amount}")

# emp1=Employee("Harry")
# emp1.raise_amount=0.3
# emp1.showDetails()
# # or
# # Employee.showDetails(emp1)
# emp2=Employee("Rohan")
# emp2.showDetails()

        
# class Employee:
#    companyName ="Apple"
#    def __init__(self,name):
#      self.name = name
#      self.raise_amount=0.02
#    def showDetails(self):
#       print(f"The name of the Employee is {self.name} and the raise amount {self.companyName} is {self.raise_amount}")

# emp1=Employee("Harry")
# emp1.raise_amount=0.3
# emp1.companyName="Apple India"  # this is used to change the company name 
# emp1.showDetails()

# # or
# # Employee.showDetails(emp1)
# emp2=Employee("Rohan")
# emp2.companyName="Apple USA"
# emp2.showDetails()
        
        
# class Employee:
#    companyName ="Apple"
#    def __init__(self,name):
#      self.name = name
#      self.raise_amount=0.02
#    def showDetails(self):
#       print(f"The name of the Employee is {self.name} and the raise amount {self.companyName} is {self.raise_amount}")

# emp1=Employee("Harry")
# emp1.raise_amount=0.3
# emp1.companyName="Apple India"  # this is used to change the company name 
# emp1.showDetails()
# Employee.companyName = "Google"
# print(Employee.companyName)

# # or
# # Employee.showDetails(emp1)
# emp2=Employee("Rohan")
# emp2.companyName ="Nestle"
# # emp2.companyName="Apple USA"
# emp2.showDetails()
        

class Employee:
   companyName ="Apple"
   noOfEmployees=0
   def __init__(self,name):
     self.name = name
     self.raise_amount=0.02
     Employee.noOfEmployees +=1
   def showDetails(self):
      print(f"The name of the Employee is {self.name} and the raise amount in {self.noOfEmployees} sized {self.companyName} is {self.raise_amount}")

emp1=Employee("Harry")
emp1.raise_amount=0.3
emp1.companyName="Apple India"  # this is used to change the company name 
emp1.showDetails()
Employee.companyName = "Google"
print(Employee.companyName)

# or
# Employee.showDetails(emp1)
emp2=Employee("Rohan")
emp2.companyName ="Nestle"
# emp2.companyName="Apple USA"
emp2.showDetails()
        
        
        
        
#         Class Variables

# Class variables are defined at the class level and are shared among all instances of the class. This means that if one instance changes the value of a class variable, the change will be reflected across all instances of that class. Class variables can be accessed using the class name or through any instance that has been created.



# Instance variables are defined at the instance level and are unique to each instance of the class. They are defined inside the __init__ method and are usually used to store information that varies from one instance to another.
# For example, the name of an employee is an instance variable since each employee has a different name.

