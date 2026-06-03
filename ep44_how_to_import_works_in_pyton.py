# import in python of loading code from a python
# module into the current script .
# This allows you to use the function and variable 
# defined in the module in your current
# script ,as well as any additional module
# that the imported module may depends on.

# import math
# # math.floor(4.2343)

# result =math.sqrt(9)
# print(result)

# # from keyword

# from math import sqrt,pi

# result=sqrt(9)*pi
# print(result)



# from math import * 
# import * means importing everything
# math.py  is an inbuilt module ,all function going inside it
# ,or variable which are available can be used here.

# This is generally not recomended as it can lead to confusion and 
# make it harder to
# understand where specific function and variable are coming from.



# The "AS "keyword
# from math import pi ,sqrt as s
# import math as m

# result = m.sqrt(9)*m.pi
# print (result )# op 9.424777.......
# # print (m.pi )  # op 3.14159........



# The dir function

# it is use to view the names of all the function and v
# ariable defined in a module .
# This can be helpful for exploring and understanding the contents of a 
# new module.

# import math
# print (dir(math))


# from harry import welcome ,harry
# import math
# print (dir(math))
# print (math.nan,type(math.nan))
# welcome()
# print (harry)




from harry import *
import math

# print (dir(math))
# print (math.nan,type(math.nan))
# welcome()
# print (harry)




    


