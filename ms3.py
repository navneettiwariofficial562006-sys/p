# squaring all the elements list
# with comp
lst=[2,5,6,12]
square_list=[]
for num in lst :
    square_list.append(num*num)
    print ("Square (normal method):",square_list)
    
    # without comp
lst=[2,5,6,12]
square_list=[x*x for x in lst]
print ("square (list comprehenson):",square_list)
    
    