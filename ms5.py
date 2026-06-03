# friends name dict nu add nuif not exist y
friends ={
    "om":"9545243151",
    "smit":"9545243152",
    "mokshit":"9545243153"
    
    
}
print ("Friend lsit (sorted):")
for name in sorted (friends):
    print(name,":",friends[name])
search =input("enter name to search :")
if search in friends:
    print ("found :",friends [search ])
else:
    num =input ("enter name to search :")
if search in friends:
    print ("found:",friends[search])
else:
    num =input ("name not found .enter numbe to add:")
    friends[search]=num
    print ("updated friends list:",friends)
        