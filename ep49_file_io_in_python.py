# f=open("myfile.txt","r") rading a file
# # Before we can perform any operations on a 
# # file, we must first open it. Python 
# # provides the open() function to open a
# # file. It takes two arguments: the name of
# # the file and the mode in which the 
# # file should be opened. The mode can 
# # be 'r' for reading, 'w' for writing, or 'a' for 
# # appending.

# # print(f)
# text=f.read()
# print(text)
# f.close()


# writing a file
# f=open("myfile2.txt","w")
# text=f.read()
# print(text)
# f.close()

# texting a file
# f=open("myfile2.txt","rt")
# text=f.read()
# print(text)
# f.close()

# biary a file
# f=open("myfile2.txt","rb")
# text=f.read()
# print(text)
# f.close()

# # f=open("myfile2.txt","t")
# text=f.read()
# print(text)
# f.close()



# a=open("pa 2.py","w")
# text=a.read()s
# print(text)s
# a.close



# odes in file

# There are various modes in which we can open files.

# read (‘r’): This mode opens the file for reading only and gives an error if the file does not exist. This is the default mode if no mode is passed as a parameter.

# write (‘w’): This mode opens the file for writing only and creates a new file if the file does not exist.

# append (‘a’): This mode opens the file for appending only and creates a new file if the file does not exist.

# create (‘x’): This mode creates a file and gives an error if the file already exists.

# text (‘t’): Apart from these modes we also need to specify how the file must be handled. ‘t’ mode is used to handle text files. It refers to the text mode. There is no difference between ‘r’ or ‘rt’ or ‘w’ and ‘wt’ since text mode is the default. The default mode is ‘r’ (open for reading text, synonym of ‘rt’).

# binary (‘b’): Used to handle binary files (images, PDFs, etc.).


# writing a file(writing a file overwrites its contents)

# f=open("myfile.txt","w")
# f.write ("Hello ,world!")
# # text=f.read()
# # print(text)
# f.close()



# Another way  to do the same 

with open ("myfile.txt","a") as f:
    f.write("Hey I am inside with")











