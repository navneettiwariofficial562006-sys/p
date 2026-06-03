
  
#   in Python, the seek() and
#   tell() functions are used to work 
#   with file objects and their positions
#   within a file. These functions are 
#   part of the built-in io module, 
#   which provides a consistent 
#   interface for reading and writing
#   to various file-like objects, such 
#   as files, pipes,
#   and in-memory buffers.
  
#  seek() function allows you to move 
#  the current position within a file 
#  to a specific point.
# The position is specified in bytes, 
# and you can move either forward or 
# backward from the current position.

#  tell() function returns the 
#  current position within the file,
#  in bytes.
# This can be useful for keeping track of
# your location within the file or 
# debugging file operations.'\
    
    
# #seek 
# with open ("file.txt","r") as f:
#     print(type(f))
# # Move to the 10th byte in the file 
#     f.seek(10)
# # Read the next 5 byte
#     data =f.read(5)
#     print (data)
    
    
    
# # tell
# with open ("file.txt","r") as f:
#     print(type(f))
# # Move to the 10th byte in the file 
#     f.seek(10)
# # Read the next 5 byte
#     print(f.tell())
#     data =f.read(5)
#     print (data)
    

# truncate() function 

# When you open a file in Python using 
# the open function,
# you can specify the mode as 'w' or 'a'.
# If the mode is 'w', the file will be
# truncated (emptied) before writing new data to it.
# However, if you want to truncate the 
# file to a specific size, you can use 
# the truncate() function.

# Here is an example of how to use the truncate() function:


with open("sample.txt","w") as f:
    f.write("Hello world3!")
    f.truncate(5)
    
with open("sample.txt","r") as f:
 print(f.read())