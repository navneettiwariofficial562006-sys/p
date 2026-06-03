# class Emplpoyee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary =12000

# # e = Emplpoyee("Harry",12000)
# # print(e.name)
# # print(e.salary)

# # string = "Jhon-12000"
# # e = Emplpoyee(string.split("-")[0],string.split("-")[1])
# # print(e.name)
# # print(e.salary)

        
# TO do the same thing in easy way
class Emplpoyee:
    def __init__(self,name,salary):
        self.name = name
        self.salary =12000

    @classmethod
    def fromStr(cls,string):
        return cls(string.split("-")[0],string.split("-")[1])
    # int(string.split("-")[1])
    
    
e1 = Emplpoyee("Harry",12000)
print(e1.name)
print(e1.salary)

string = "Jhon-12000"
e2 = Emplpoyee.fromStr(string)
print(e2.name)
print(e2.salary)

        


class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
        
    @classmethod
    def from_string(cls,string):
     name,age =string.split(",")
     return cls(name,int(age))
 
            #    from_string(string)
person =Person.from_string("Jhon Doe ,30")
print(person.name,person.age)
        
