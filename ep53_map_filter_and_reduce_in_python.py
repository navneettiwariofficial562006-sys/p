# In Python, the map, filter, and reduce functions are built-in functions that allow you to apply a function to a sequence of elements and return a new sequence. These functions are known as higher-order functions, as they take other functions as arguments.


# map
# The map function applies a function to each element in a sequence and returns a new sequence containing the transformed elements. The map function has the following syntax:

# map(function, iterable)


# The function argument is a function that is applied to each element in the iterable argument. The iterable argument can be a list, tuple, or any other iterable object.

# Here is an example of how to us

# def cube (x):s
    # return x*x*x
# print(cube (2))

# print(cube (2))



# l=[1,2,4,6,4,3]
# newl=[]          general method to do this
# for item in l:
#     newl.append(cube(item))
# print(newl)
 
  
# or we could use lambda
# newl=list(map(lambda x: x*x*x,l))
# print(newl)


    # map method
# l=[1,2,4,6,4,3]
# newl=list(map(cube,l))
# print(newl)



# filter
# he filter function filters a sequence of elements based on a given predicate (a function that returns a boolean value) and returns a new sequence containing only the elements that meet the predicate.
# The filter function has the following syntax:

# filter(predicate, iterable)


# The predicate argument is a function that returns a boolean value and is applied to each element in the iterable argument.
# The iterable argument can be a list, tuple, or any other iterable object.


# def filter_function(a):
# #  return a>4
# #  return a>3
#  return a>2
# newnewl=list(filter(filter_function,l))
# print(newnewl)



# # reduce
# The reduce function is a higher-order function that applies a function to a sequence and returns a single value. It is a part of the functools module in Python and has the following syntax:
# reduce(function, iterable)
# The function argument is a function that takes in two arguments and returns a single value.
# The iterable argument is a sequence of elements, such as a list or tuple.
# The reduce function applies the function to the first two elements in the iterable and then applies the function to the result and the next element, and so on. The final result is then returned.




from functools import reduce
# list of number
numbers=[1,2,3,4,5]
numbers=[1,2,3,4,5]
# calculate the sum of the number using the reduce function
def mysum(x,y):
    return x+y
sum=reduce(lambda x,y:x+y,numbers)
# or
sum =reduce(mysum,numbers)
print(sum)