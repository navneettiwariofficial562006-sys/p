# a=5
# b=100
# print(id(a))
# print(id(b))
# # a is b


# a=5+4j 
# # print (type (a))


# b=int(a)
# print (b,type(b))


# a=5 
# # # print (a,type(a))

# b=str(a)
# print (b,type(b ))


# a="52.4"
# # print (a,type (a ))

# b=float (a)
# print (b,type (b))



# if else statement 

# a=44
# b=45
# if b>a:
#     print ("b is greater than a")

# a=int(input ("Enter number "))
# if a%2==0:
#    print ("a is even number ")
# else:
#     print ("a is odd number")
   
   
   
   
#    if elif else 
# a= int (input ("enter a number"))
# b=int (input ("enter a number"))
# if b>a:
#     print ("b is greater than a")
# elif a==b:
#     print ("a and b are equal")
# else :
#     print ("a is greater than b")



# 3 largest number 
# a=int(input ("enter a number"))
# b=int(input ("enter a number"))
# c=int(input ("enter a number"))
# if a>b>c:
#     print ("a is the largest number")
# elif b>c>a:
#     print ("b is the largest number")
# else:
#     print ("c is largest ")



    # nested if 
    
# x=41
# if x>10:
#     print("Above ten")
#     if x>20:
#         print ("and also above 20!")
#     else:
#         print ("but not above 20.")
# else:
#     print ("number below 10")


# x=41
# if x>10:
#     print("Above ten")
    
# elif x>20:
#     print ("and also above 20!")
# else:
#     print ("number below 10")
    
# here in nested if we take both if statememt together,but in if elif we take line by line.


# marks=int (input ("enter total marks"))
# if marks >=40:
#     print ("passed ,but with marginal marks")
#     if marks>=60 :
#      print ("c Grade")
#     elif marks>=75:
#       print ("B Grade")
#     elif marks>=90:
#         print ("A Grade")
# else:
#     print ("Fail")
    
    
    
# marks=int (input ("enter total marks"))
# if marks >=40:
#     print ("passed ,but with marginal marks")
#     if marks>=60 :
#      print ("c Grade")
#     elif marks>=75:
#      print ("B Grade")
#     else:
#         print ("A Grade")
      
# else:
#     print ("Fail")
    
    
# for loop 


# fruits=["apple","banana","cherry"]
# for x in fruits:
#     print (x)
    
# string1=str(input("enter your string"))
# for i in string1:
#     print (i)


# range () fn

# for i in range (6):
#     print (i)



# x=int(input ( "enter some number")) 
# for x in range (0,int(x)):
#  print ("hi")
 
 
#  break statement 


# fruit =["apple","banana","cherry"]
# for x in fruit :
#     print (x)
#     if x=="apple":
    #  break
#   after apple is printed ,the  program will stop running 

# for i in range ():
#  print(i)
#  break

# for i in range (10):
#  print(i)
#  if i==4:
#   print ("number is 4")
#   break

# for i in range (10):
#  print(i)
#  if i==4:
#   print ("number is 4")
#   break
#  print("python")
 
 
#  continue statement :


# fruit =["apple","banana","cherry"]
# for x in fruit :
#     print (x)
#     if x=="banana":
#      print ("x is banana")
#      break
#     else :
#         continue


# above just casual code

# fruit =["apple","banana","cherry"]
# for x in fruit :
#     if x=="banana":
#            continue
#     print (x)
  
  
  
# for i in range(5, 11):
#     print(i)
#     if i == 9:
#         print("hi")
#         continue
#     print("hello")
    
    
# while loop

# Print i as long as i is less than 6:

# i=1
# while i<6:
#     print(i)
#     i+=1
    
# i=0
# while i<5:
#     print ("we are learning python ")
#     i+=1





    
#     Example: Addition of First 10 Numbers
# Using while loop



# n = 10
# i = 1
# sum1 = 0

# while i <= n:
#     sum1 += i
#     i += 1

# print("Sum is :", sum1)

    



# Using for loop
sum1=0
for i in range(1,11):    
            sum1+=i
print("sum is : ",sum1)


