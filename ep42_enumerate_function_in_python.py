# enumertae function is a built in function in python that allows you to loop over
# a sequence such as list ,tuple ,string etc 
# and get the index of each element in the sequence at the same time .


# marks=[12,56 ,32,98,12,45,1,4]
# index=0
# for mark in marks:
#     print (mark)
#     if (index ==3):
#         print ("Harry ,awesome !")
#     index +=1
        
        
 # easy way to write the same code 



# marks=[12,56 ,32,98,12,45,1,4]
# # index=0
# for index, mark in enumerate (marks):
#     print (mark)
#     if (index ==3):
#         print ("Harry ,awesome !")
#     index +=1
    
    
    # changing the from start function
    
marks=[12,56 ,32,98,12,45,1,4]
# index=0

for index, mark in enumerate (marks ,
start =1):
    
    print (mark)
    if (index ==3):
        print ("Harry ,awesome !")
    index +=1
    
# so we normally start with 0 but in this case we start from 1