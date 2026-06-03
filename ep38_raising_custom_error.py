# a=int(input("Enter any values between 5 and 9"))
# if(a<5 or a>9):
#  raise ValueError("Value should be between 5 and 9")  

# if we have an error in 12 line because of 5 line that
# be avoided by like a pro programer who try to 
# find error in 5 code line before reaching 12 line 
# u can use r.
# for that u can use raise which which help in handeling 
# error before moving from 5 to 6 .
# Draw back :if the user giive wrong input
# then error raise will aact and stop the futher 
# work.


# Custom exception important 
    # crating a new class that is 
    # derived from the built in exception class




a=str(input("enter anything:"))
if a=='Quit':
    print("Continue")
else:
    raise ValueError("Value should be QUIT")
