# match the cases
# simple calcualator

a=int(input ("enter your value:"))
b=int(input ("enter your value:"))

print("\nchose your operation")
print("1.addition")
print("2.substraction")
print("3.multiplication")
print("4.division")

choice=int(input ("\n enter your choice(1-4):"))
match choice:
    case 1:
        print("result:",a+b)
        
    case 2:
        print("result:",a-b)
    case 3:
        
        print("result:",a*b)
    case 4 if b!=0:
        
        print("result:",a//b)
    case 4:
        
        print("division by 0 is not allowed ")
    case _:
        print("invalid choice")
    


