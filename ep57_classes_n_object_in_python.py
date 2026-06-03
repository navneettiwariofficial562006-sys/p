
# A class is a blueprint or a template for creating objects, providing initial values for state (member variables or attributes), and implementations of behavior (member functions or methods). The user-defined objects are created using the class keyword.

# Creating a Class:

# Let now we create a class using the class keyword.

# class Details:
#     name = "Rohan"

# Creating an Object:

# Object is the instance of the class used to access the properties of the class.
# Now let's create an object of the class.



# SELF PARAMETER
# The self parameter is a reference to the current instance of the class, and is used to access variables that belong to the class.

# It must be provided as the extra parameter inside the method definition.


class Person:
    name="Harry"
    occupation="Software Developer"
    networth=10
    def info(self):
        print(f"{self.name} is a  {self .occupation}")
        
        
        
# a=Person()
# # a.name ='Shubham'
# # a.occupation='Accountant'
# # print(a.name,a.occupation)
# a.info()

a=Person()
b=Person()
c=Person()

a.name ='Shubham'
a.occupation="Accountant"
b.name="Nikita"
b.occupation="HR"
# print(a.name,a.occupation)

a.info()
b.info()
c.info()




