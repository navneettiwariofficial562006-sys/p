# s1={1,2,5,6}
# s2={3,6,7}
# print(s2.union(s1))
# s2.update(s1)
# s1.update(s2)
# print(s1,s2)


# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities2={"Tokyo","Seoul","kabul","Madrid"}
# cities3=cities.union(cities2)#uncommon together

# cities3=cities.intersection(cities2)#common together

# print(cities3)



# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities2={"Tokyo","Seoul","kabul","Madrid"}
# cities.intersection_update(cities2) 
# print(cities)



# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities2={"Tokyo","Seoul","kabul","Madrid"}
# cities3 = cities.symmetric_difference(cities2) #all uncommon together
# print(cities3)



# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities2={"Seoul","kabul","Madrid"}
# cities3 = cities.difference(cities2) #items only present in original set and not in both sets.
#difference update same as above but where difference method return a new set where as differene update method update into the existing set from another set


#update and union
#Intersection and intersection update
#symmetric difference and summetric difference update





#isdisjoint()
#  .isdisjoint() is a set method that checks whether two sets have no common elements.
# set1.isdisjoint(set2)
# Returns True → if the sets are disjoint (no overlap).

# Returns False → if the sets share at least one element.

# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities2={"Seoul","kabul","Madrid"}
# print(cities.isdisjoint(cities2))



#issuperset()
# In Python, .issuperset() is a set method that checks if one set contains all the elements of another set.
# set1.issuperset(set2)
# # Returns True → if set1 contains every element of set2.
# Returns False → if even one element of set2 is missing in set1.
# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities2={"Seoul","kabul","Madrid"}
# print(cities.issuperset(cities2))


# issubset
# .issubset() is a set method that checks if all elements of one set are present in another set.
# set1.issubset(set2)
# Returns True → if every element of set1 is in set2.
# Returns False → if set1 has at least one element not in set2.
# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities2={"Seoul","kabul","Madrid"}
# print(cities.issubset(cities2))



# add
# if you want to add a single item to set use the add() method
# The .add() method is used to insert a single element into a set.
# Syntax:
# set_name.add(element)
# If the element is not already present, it gets added.
# If the element already exists, nothing happens (because sets don’t allow duplicates).
# cities={"Tokyo","Madrid","BTerlin","Delhi"}
# cities.add ("Helsink")
# print(cities)


#remove()/discard()
# In Python sets, both .remove() and .discard() are used to delete an element — but there’s a key difference.

#  set.remove(element)
# Removes the given element.
# Raises an error (KeyError) if the element is not present.
# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities.remove("Tokyo")
# print(cities)



# 🔹 set.discard(element)
# Removes the given element.
# Does nothing if the element is not present (no error).
# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities.discard("Tokyo2")
# print(cities)





#pop
# t
# his method removes the last item of the set but the catch is that 
# catch is that we dont know which item gets popped as sets are unordered 
# However ,you can access the popped item if you assign the pop( ) method to a variable
# cities={"Tokyo","Madrid","Berlin","Delhi"}
# item =cities.pop()
# print (cities)
# print(item)



# del
# del is not a method , rather its a keyword which deletes the set entirely
# cities={"Tokyo","Madrid","Berlin","Delhi"}
# del cities
# print (cities)


# clear 
# This method clear all the items int the set and print an empty set.
# cities={"Tokyo","Madrid","Berlin","Delhi"}
# cities .clear()
# print (cities)


# info
# you can also check if an item exists in the set or not
info ={"Carla",19 ,False ,5.9}
if "Carla" in info:
    print ("Carla is present.")
else :
    print("Carla is absent.")
