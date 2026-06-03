# to add something in tuple ,we first convert into list and then add the data and then it into tuple again
# countries =("Spain","Italy",'India',"England","Germany")
# temp=list(countries)            #temp is a variable
# temp.append("Russia")       #add item 
# temp.pop(3)                 #remove item
# temp[2]="Finland"           #change item
# countries=tuple(temp)
# print(countries)


# we can directly  concantenate two tuple without changing them into list

# countries = ("pakistan","afghanistan","bangladesh","shrilanka")
# countries2 =("vietnam","india","china")
# southeastasia=countries+countries2
# print(southeastasia)

Tuple1=(0,1,2,3,2,3,1,3,2)
# res = Tuple1.count(1)
# print('count of 1 in Tuple is:',res)

# res = Tuple1.index(3) 
# print('index of 3 in Tuple is:',res)

# res = Tuple1.index(3,4,8) 
# ie no of time ocurrence of 3 in between  4th and 8th term (1st is0th ie 0) 
# print('index of (3,4,5) respectively in Tuple is:',res)


res=len(Tuple1)
# ie no of time ocurrence of 3 in between  4th and 8th term (1st is0th ie 0) 
print('length of tuple1 respectively in Tuple is:',res)



  