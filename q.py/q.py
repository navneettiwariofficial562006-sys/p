# Q3
# a=[3,5,6,56,7]
# d =float(input ("Enter the number u want to square:"))
# c=i**2
# for i in a:
#     if (i==d):
#      print("The number is present in a")
#     # else:
#     #  print(i!=d)
# print (c)
      
      
      
# import math
# d =float(input ("Enter the number u want to square:"))
# c=math.pow(d,3)
# print (c)


# Q4

## 1
# b=float (input("Enter the base of the triangle:"))
# h=float (input("Enter the hight of the triangle:"))
# area=(1/2)*(b*h)
# print (area)


##2
# import math
# a=float(input("1st side of triangle:"))
# b=float(input("2nd side of triangle:"))
# c=float(input("3nd side of triangle:"))
# s=(a+b+c)/2
# d=(s)*(s-a)*(s-b)*(s-c)
# area= math.sqrt(d)
# print(area)


##Q5
# x=float(input ("enter some number:"))
# y=float(input ("enter some number:"))
# for x in y :
#     print (x)
# for y   
# a = 10
# b = 20

# a, b = b, a

# print(a, b)   # 20 10


# a = 10
# b = 20

# temp = a
# a = b
# b = temp

# print(a, b)


# a = 10
# b = 20

# a = a + b
# b = a - b
# a = a - b

# print(a, b)



# #Q6
# km=miles×1.60934
# k=float(input("enter your measurement "))
# m=float(input("enter your measurement "))
# k=m*1.60834
# print(k)


##7
# a=float(input("enter some number:"))
# if a>=0:
#  print ("the number is positive  ")
# else:
#     print ("the number is negative")

##8
# a=int(input("enter some number:"))
# b=2
# if a%b==0:
#     print ("a is even")
# else:
#     print ("a is an odd ")


##9
# cond for leap year
# 1.366 days
# 2.year/4 shold be a real number
# 3.feb should have 29 days


# y=int(input ("Enter the year u want to cheack: "))
# m=int(input ("enter number of days in second month:"))
# d=int(input("enter the number days in the given year:"))
# if y%4==0:
#     print ("y is a leap year")
# elif m==29:
#     print ("y is a leap year")
# elif d ==366:
#       print ("y is a leap year")
# else :
#       print ("y is not a leap year")
     
    
    
##Q11
# 5
# division of 5  to a real reminder is only posible by 1,5 .
# import math
# a=int(input("Enter a number :"))
# b=int("inf")
# if a%b==0 and a%1==0:
#     print ("a is a prime number")
# else:
#     print ("a is a composite number")

# a = int(input("Enter a number: "))

# if a <= 1:
#     print("Not a prime number")
# else:
#     for i in range(2, int(a**0.5) + 1):
#         if a % i == 0:
#             print("Composite number")
#             break
#     else:
#         print("Prime number")


# #Q12
# import random
# # a be some number given by module which we can take as an otp given partyA
# a=random.randint(1000,9999)
# print(a)
# breakpoint


# b=float(input ("The otp given by party A to party B  "))
# if a==b :
#  print ("Asses granted")
     
# elif a!=b:
#  print ("Asses not granted")
 
# else :
#  print ("resend the otp ")
 
 
#  ##13
 
# # a=int (input ("enter a number"))
# b=int (input ("enter a number"))
# c=int (input ("enter a number"))

# for a in range(b,c+1):
    
#  if a <= 1:
#      print(a,"Not a prime number")
#  else:
#      for i in range(2, int(a**0.5) + 1):
#          if a % i == 0:
#              print(a,"Composite number")
#              break
#      else:
#          print(a,"Prime number")
# print(a,'is a prime number')
                

      
      
# #Q15
# a=int(input("a be some number :"))
# # # let f be the fatorial of a
# # f=a*(a-1)*(a-2)*(a-3)
# f=1
# for i in range (1,a+1):
#     f=f*i
# print (f)


# ##16
# a=int(input ("let a be the number for which the table is made:"))
# b=int (input ("enter the "))
# # for i in range(1,b+1):
# #     # b=a*i
# #     # print (b)
    
# #  print(a,"*",i,"=",a*i)
 
# i=1
# while i==10:
#  print(a,"*",i,"=",a*i)
#  i+=1
    

##17


##18


# num = int(input("Enter a number: "))

# # convert number to string to count digits
# power = len(str(num))

# # calculate sum of digits raised to the given power
# temp = num
# total = 0

    # while temp > 0 and :
    #     digit = temp % 10
    #     total += digit ** power
    #     temp //= 10

# # check condition
# if total == num:
#     print( "is an Armstrong number")
# else:
#     print("is not an Armstrong number")


##q19

# a=int (input ("Enter the lower limit "))
# b=int (input ("Enter the upper limit "))
# for num in range (a,b+1):
#  order=len(str(num))
#  temp=num
#  sum=0
#  while temp>0:
#      digit =temp%10
#      sum+=digit**order
#      temp//=10
#  if num==sum:
#      print(num)
    
    
    
    
    
##Q20
# n=int(input("enter a number"))
# # for i in (1,n+1):
# #   sum+=
# #   sum=0 
# # # print (sum)
# # sum=n*(n+1)*0.5
# # print(sum)


# k=0
# while n>0:
#     k+=n
#     n-=1
# print (k)
    


# ##21
# # let n be the power of 2 .
# import math


# a=int (input ("enter some number"))
# n=math .log2(a)
# print (n)
# # n=0
# # while n>=0:
# #   if a!=2**n:
# #     print ("n not  exists")
# #   else :
# #     print (a==2**n,"n exsits")



# nterms=int (input ("entern number of terms here:"))
# result=list(map(lambda x:2**x,range(nterms+1)))

# print(result)
# for i in range(nterms+1):
#      print ("the value of 2 raised to power",i,"is",result[i])
     
     
##22

# 1

# a=int(input("let a be number:"))
# # b=1
# for i in range(1,501):
#     # print((a//i))
#     if (a/i)==int(a/i):
#         print (i,"are number which can devide a")

#2

# a=int(input("let a be number:"))
# b=list(filter(lambda i: a%i==0,range(1,100)))
# print(b)


##23
# a=int(input("enter a number :"))
# print(bin(a))
# print(oct(a))
# print(hex(a))

# ##24
# char ="a "
# print ("the ASCII value of",char,"is",ord(char))

##25
# Factors of 12 → 1, 2, 3, 4, 6, 1
# Factors of 18 → 1, 2, 3, 6, 9, 18
# Common = 1, 2, 3, 6
# HCF = 6


# a = int(input("Enter the first number: "))
# b = int(input("Enter the second number: "))

# hcf = 1

# for i in range(1, min(a, b) + 1):
#     if a % i == 0 and b % i == 0:
#         hcf = i

# print("HCF is:", hcf)

##Q26
1
# a=int(input("let a be number:"))
# lst = []
# # b=1
# for i in range(1, a+1):
#     if (a/i)==int(a/i):
#      lst.append(i)

#     print(lst)

2
# a=int(input("let a be number:"))
# lst = []
# # b=1
# for i in range(1, a+1):
#     if a%i==0:
#      lst.append(i)

#     print(lst)

# 3
# a = int(input("Let a be number: "))

# lst = []   # empty list

# for i in range(1, a + 1):
#     if a % i == 0:
#         print(i)        # prints factor
#         lst.append(i)   # stores factor in list

# print("List of factors:", lst)

      


##Q27
# 1

# import tkinter as tk

# # main window
# root = tk.Tk()
# root.title("Mini Calculator")

# # input box
# entry = tk.Entry(root, width=25, borderwidth=5, font=("Arial", 14))
# entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

# # button click function
# def button_click(value):
#     entry.insert(tk.END, value)

# # clear function
# def button_clear():
#     entry.delete(0, tk.END)

# # equal function
# def button_equal():
#     try:
#         result = eval(entry.get())
#         entry.delete(0, tk.END)
#         entry.insert(0, result)
#     except:
#         entry.delete(0, tk.END)
#         entry.insert(0, "Error")

# # button layout
# buttons = [
#     '7', '8', '9', '/',
#     '4', '5', '6', '*',
#     '1', '2', '3', '-',
#     '0', '.', 'C', '+'
# ]

# row = 1
# col = 0

# for b in buttons:
#     if b == 'C':
#         btn = tk.Button(root, text=b, width=5, height=2, command=button_clear)
#     else:
#         btn = tk.Button(root, text=b, width=5, height=2, command=lambda x=b: button_click(x))
#     btn.grid(row=row, column=col, padx=5, pady=5)
#     col += 1
#     if col > 3:
#         col = 0
#         row += 1

# # equal button at bottom
# equal_button = tk.Button(root, text="=", width=22, height=2, command=button_equal)
# equal_button.grid(row=row, column=0, columnspan=4, padx=5, pady=5)

# root.mainloop()

# 2



# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))

# operators = ["+","-","*","/","//","**"]

# print("Choose operator:")
# print("0:+  1:-  2:*  3:/  4://  5:**")

# d = int(input("Enter operator number: "))

# op = operators[d]

# if op == "+":
#     print(a + b)
# elif op == "-":
#     print(a - b)
# elif op == "*":
#     print(a * b)
# elif op == "/":
#     print(a / b)
# elif op == "//":
#     print(a // b)
# elif op == "**":
#     print(a ** b)



##28
# import random,itertools
# # total number of card is 52
# # 52 cards total

# # divided into 4 suits: ♠ Spades, ♥ Hearts, ♦ Diamonds, ♣ Clubs

# # each suit has 13 cards (A, 2–10, J, Q, K)

# deck =list(itertools.product(range(1,14),["Spade","Club","Hearts","Dimond"]))

# random.shuffle(deck)
# print (deck)

# for i in range(5):
#     print (deck [i][0],"of",deck[i][1])
    

##29
# import calendar
# t=int(input ("enter time"))

# d=int(input("enter the  day of month u want to search"))
# m=int(input("enter the month  of year u want to search"))
# y=int(input("enter the year u want to search"))
# calendar=calendar.month(y,m)
# print(calendar)
# # @2
# import calendar

# d = int(input("Enter day: "))
# m = int(input("Enter month: "))
# y = int(input("Enter year: "))

# # returns 0 = Monday ... 6 = Sunday, or raises error if invalid
# try:
#     day_index = calendar.weekday(y, m, d)
#     print("Valid date. Day index is:", day_index)
# except:
#     print("Invalid date")



# from datetime import datetime

# daytime = datetime.now(y,m,d)
# print("Current date and time:", daytime)

# # for d in range (1,32) and m=


##Q30

# def fibonacci():
# n = int(input("Enter number of terms: "))

# 1) Function to get the nth Fibonacci number
# def fibonacci(n):
#     if n <= 0:
#         return 0
#     elif n == 1:
#         return 1

#     a, b = 0, 1
#     for i in range(2, n + 1):
#         a, b = b, a + b
#     return b

# print(fibonacci(6))   # output: 8

#  2) Display the Fibonacci sequence for n terms
# n = int(input("Enter number of terms: "))

# a = 0
# b = 1

# for i in range(n):
#     print(a, end=" ")
#     c = a + b
#     a = b
#     b = c


##31
# def nns(n):
#     if n<=1:
#         return n
#     else:
#         return(n)+nns(n-1)
# n=int(input("Enter a number here:"))
# if n<=0:
#     print("Enter a positive number:")
# else:
#     print("The sum of natural upto given range is",nns(n))

##32
# def f(n):

#  if n<=1:
#         return n
#  else:
#         return(n)*f(n-1)
# n=int(input("Enter a number here:"))
# if n<=0:
#     print("Enter a positive number:")
# else:
#     print("The factorail of natural upto given range is",f(n))


##33

# a=int(input("enter a number :"))
# print(bin(a))
# print(oct(a))
# print(hex(a))
# def BtoD(n):
#     if n<=1:
#          return n
#     else:
#         return( 'The binary value is',":",(bin(n))) ,BtoD(n-1)
# n=int(input("Enter some number"))
# if n<=0:
#     print("Enter a positive number:")
# else:
#     print("The factorail of natural upto given range is",BtoD(n))

    
    
##34
# A=[[1,2,3],
#    [4,5,6],
#    [7,8,9]]

# B=[[1,2,3],
#    [4,5,6],
#    [7,8,9]]
 
# result=[[0,0,0],
#    [0,0,0],
#    [0,0,0]]
# for i in range(len(A)):
#    for j in range(len(A[0])):
#        result[i][j]=A[i][j]+B[i][j]
       
# print(result)
       
         
##35
# A=[[1,2,3],
#    [4,5,6]
#    ]
# T=[[0,0],
#    [0,0],
#    [0,0]
#    ]
# for i in range(len(A)):
#     for j in range(len(A[0])):
#      T[j][i]=A[i][j]
# # print(T)
# for i in T : 
#   print(i)


 #2     nested list comprehension.     
# A=[[1,2,3],
#    [4,5,6],
#      ]
# T=[[A[j][i] for j in range(len(A)) ]for i in range (len(A[0]))]
# for i in T:
#     print(i)

##36
# a=input("Enter a word here:")
# rev=a[::-1]
# if a==rev:
#     print("its palindrone")
# else:
#     print("its not palindrone")
    
##37

# a=input("Enter a word here:")
# empty_str=""
# b="!#$%&'()*+,-./:;<=>?@[\]^_`{|}~"


# for i in a:
#   if i not in  b:
#       empty_str+=i
# print(empty_str)
   
   
#38
# A=[[1,2,3],
#    [4,5,6],
#    [7,8,9]]

# B=[[1,2,3,4],
#    [4,2,1,2],
#    [4,2,4,2]]
 
# result=[[0,0,0,0],
#    [0,0,0,0],
#    [0,0,0,0]]
# for i in range(len(A)):
#    for j in range(len(B[0])):   
#      for k in range (len(B)):
#       result[i][j]+=A[i][k]*B[k][j]
# # print (result)
# for i in result:
#     print(i)
    
##39
# A="Harry Potter and the Goblet of Fire"
# # for i in A:
# #     print(list(i))
# w=A.split()
# # print(w)
# for i in range (len(w)):
#     w[i]=w[i].lower()


# # print(w)
# w.sort()
# # print(w)

# for i in w:
#     print(i)
    
##40
# union(a|b)-add of a in b without repeating any element
# itersectio(a&b)-common element in a and b.
# difference(a-b)- a-b means only the element of a will be there ,no common element and element of b  in new set.
# symetric diff (a^b)-add element of a and b after removing common eleent in a and b.
# A={1,2,4,5,6,8,5,4,}
# B={3,8,5,1,55,7,}
# print ("The union is",A|B)
# print ("The intersection is",A&B)
# print ("The difference is ",A-B)
# print ("The sym diff id ",A^B)

##41

# 1
# a="Harry Potter and the Goblet of Fire"
# vowel="aeiou"
# a=a.casefold()
# # print(a)
# count={}.fromkeys(vowel,0)
 
# for char in a:
#     if char in count :
#         count[char]+=1
# print(count)       


# 2
# a="Harry Potter and the Goblet of Fire"
# vowel="aeiou"
# a=a.casefold()
# count={key:sum([1 for char in a if char ==key])for key in vowel }
# print(count)

##42

# import PIL
# from PIL import Image
# img=PIL.Image.open("C:/Users/Navne/OneDrive/Pictures/image.png")
# width,height=img.size
# print(width,"x",height)



###learn how to istall pillow module tommorow
import PIL
from PIL import Image

img = PIL.Image.open("C:/Users/Navne/OneDrive/Pictures/image.png")
width, height = img.size
print(width, "x", height)


