# class MyClass:
#  def __init__(self,value):
#      self._value= value
#  def show(self):
#   print(f"Value is {self._value}")
      
#  @property
#  def value(self):
#       return self._valu
  
# obj= MyClass(10)
# obj.show()
     
class MyClass:
 def __init__(self,value):
     self._value= value
 def show(self):
  print(f"Value is {self._value}")
      
 @property
 def value(self):
      return self._valu
  
obj= MyClass(10)
print(obj._value)
obj.show()
     
    # but if we dont want to print this , but we want to make a property name 10xvalue,then
     
    
class MyClass:
 def __init__(self,value):
     self._value= value
 def show(self):
  print(f"Value is {self._value}")
      
 @property
 def ten_value(self):
      return 10* self._value
  
obj= MyClass(10)
# obj.ten_value=67,in this we will get error
print(obj.ten_value)
obj.show()



class MyClass:
 def __init__(self,value):
     self._value= value
 def show(self):
  print(f"Value is {self._value}")
      
 @property
 def ten_value(self):
      return 10* self._value
  
 @ten_value.setter
 def ten_value(self,new_value):
      self._value=new_value/10
  
obj= MyClass(10)
obj.ten_value=67 #in this we will get error
print(obj.ten_value)
obj.show()




# Getters

# Getters in Python are methods that are used to access the values of an object’s properties. They are used to return the value of a specific property, and are typically defined using the @property decorator. Here is an example of a simple class with a getter method:

# class MyClass:
#     def __init__(self, value):
#         self._value = value

#     @property
#     def value(self):
#         return self._value


# In this example, the MyClass class has a single property, value, which is initialized in the init method. The value method is defined as a getter using the @property decorator. When we access the value property, the getter method is called automatically.

# To use the getter, we can create an instance of the MyClass class, and then access the value property as if it were an attribute:

# obj = MyClass(10)
# print(obj.value)

# Right-side code (main.py):
# class MyClass:
#     def __init__(self, value):
#         self._value = value

#     def show(self):
#         print(f"Value is {self._value}")

#     @property
#     def ten_value(self):
#         return 10 * self._value

#     @ten_value.setter
#     def ten_value(self, new_value):
#         self._value = new_value / 10

# obj = MyClass(6)
# print(obj.ten_value)
# obj.ten_value = 67
# obj.show()

# Console Output:
# 60
# Value is 6.7


# Setters

# It is important to note that the getters do not take any parameters and we cannot set a value through getter method. For that we need another method which can be defined by decorating with @<property_name>.setter

# class MyClass:
#     def __init__(self, value):
#         self._value = value

#     @property
#     def value(self):
#         return self._value

#     @value.setter
#     def value(self, new_value):
#         self._value = new_value
        