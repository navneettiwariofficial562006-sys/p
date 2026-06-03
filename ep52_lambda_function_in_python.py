# in Python, a lambda function is a small anonymous function without a name.
# It is defined using the lambda keyword and has the following syntax:

# lambda arguments : expression


# Lambda functions are often used in situations where a small function is required for a short period of time.
# They are commonly used as arguments to higher-order functions, such as map, filter, and reduce.

# Here is an example of how to use a lambda function:

# # Function to double the input
# def double(x):
#     return x * 2

# # Lambda function to double the input
# lambda x: x * 2


# The above lambda function has the same functionality as the double function defined earlier.
# However, the lambda function is anonymous, as it does not have a name.

# Lambda functions can have multiple arguments, just like regular functions.
# For example, you can write:
# lambda x, y: x + y


# def double(x):
#     return x*2
#  print(double(5))


# insted

# double =lambda x:x*2
# print(double(5))

# cube=lambda x:x*x*x
# print(cube(5))

# avg=lambda x,y: (x+y)/2
# print (avg(3,5))

# avg=lambda x,y,z: (x+y+z)/3
# print (avg(3,5,10))


def appl(fx,value):  
    return 6+fx(value)
# cube=lambda x:x*x*x
# print(appl(cube,2))  

# or

# cube=lambda x:x*x*x
print(appl(lambda x: x*x*x,2))