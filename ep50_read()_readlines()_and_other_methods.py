# readlines() method
# The readline() method reads a single line from the file.
# If we want to read multiple lines, we can use a loop.
# The readlines() method reads all the lines of the file and
# returns them as a list of strings.



# f = open('myfile.txt', 'r')
# while True:
#     line = f.readline()
#     if not line:
#         break
#     print(line)


    
# f=open("myfile.txt", "r")
# while True :
#     line=f.readline
#     print(line)
#     if not line:
#         print(line,type(line))
#         break


# f=open("myfile.txt", "r")
# i=0
# while True :
#  i=i+1
#  line=f.readline()
#  if not line:
#   break
#  m1=line.split(",")[0]
#  m2=line.split(",")[1]
#  m3=line.split(",")[2]
   
#  print(f'marks of student {i} in maths is :{m1}')
#  print(f'marks of student{i}  in english is :{m2}')
#  print(f'marks of student {i} in ssc is : {m3}')

# print (line)



# f=open("myfile.txt", "r")
# i=0
# while True :
#  i=i+1
#  line=f.readline()
#  if not line:
#   break
#  m1=int(line.split(",")[0])
#  m2=int(line.split(",")[1])
#  m3=int(line.split(",")[2])
   
#  print(f'marks of student {i} in maths is :{m1}')
#  print(f'marks of student{i}  in english is :{m2}')
#  print(f'marks of student {i} in ssc is : {m3}')

# print (line)





# writeline::The writelines() method in Python writes a sequence of
# strings to a file. The sequence can be any iterable object,
# such as a list or tuple.



f=open("myfile2.txt","w")
line=["line 1\n","line2\n","line3\n"]
f.writelines(line)
f.close()