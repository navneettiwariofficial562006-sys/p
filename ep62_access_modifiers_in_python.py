# class Employee:
#   pass

# a=Employee()
# a.emp1 = 5


# public access modifiers

# Public Access Specifier in Python

# All the variables and methods (member functions) in Python are by default public.
# Any instance variable in a class followed by the self keyword i.e. self.var_name are public accessed.


# class Employee:
#     def __init__(self):
#         self.name="Harry"


# a=Employee()
# print(a.name)




# private access modifier
# Private Access Modifier

# By definition, Private members of a class (variables or methods) are those members which are only accessible inside the class. We cannot use private members outside of class.

# In Python, there is no strict concept of “private” access modifiers like in some other programming languages. However, a convention has been established by indicating that a variable or method should be considered private by prefixing its name with an underscore ( _ ). This is known as “weak internal use indicator” and it is a convention only, not a rule. This rule states that classes can still access these “private” variables and methods. But it is generally understood that they should not be accessed or modified.

# class Employee:
#     def __init__(self):
#         self.__name="Harry2"


# a=Employee()
# # print(a.__name) #can not be accessed directly 
# print(a._Employee__name)#can be accessed  indirectly 






# name mangling

# Name mangling
# Name mangling in Python is a technique used to protect class-private and superclass-private attributes from being accidentally overridden by subclasses. Names of class-private attributes are transformed by the interpreter to include the class name, making them harder to access accidentally.

# This is achieved by prefixing the variable with two underscores ( __ ) and the interpreter adds a single leading underscore and a double underscore before accessing.

# class Employee:
#     def __init__(self):
#         self.__name="Harry2"


# a=Employee()
# # print(a.__name) #can not be accessed directly 
# print(a._Employee__name)#can be accessed  indirectly 

# print(a.__dir__())




# Protected Access Modifier

# Protected Access Modifier

# In object-oriented programming (OOP), the term “protected” is used to describe a member (i.e., a method or attribute) of a class that is intended to be accessed only within its class and its subclasses.

# In Python, the convention for indicating that a member is protected is to prefix its name with a single underscore _. For example, _myMethod. It is indicating that this method should only be accessed by the class itself and its subclasses.

# It is important to note that using the single underscore is just a naming convention and does not actually provide any protection or restriction. Access to the variable or method is still possible from outside the class. Any variable name followed by a single underscore is treated as _varName.


class Student:
    def __init__(self):
        self._name="Harry"


    def _funName(self): #protected method
     
     return "CodeWithHarry"

class Subject(Student): # inherited class

 pass
 
obj=Student()
obj1=Subject()
print(dir(obj))


# calling by object of Student class
print(obj._name)
print(obj._funName())
    # calling by object of Subject class
print(obj1._name)
print(obj1._funName())
        


