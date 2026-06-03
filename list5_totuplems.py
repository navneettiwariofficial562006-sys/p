# to create a list with 5 numbers ,arranging it in ascending order and converting it to a tuple
lst=[]
for i in range(5):
    i=int(input("enter a number:"))
    lst.append(i)
print(lst)

lst.sort()
print(lst)
print(tuple(lst))