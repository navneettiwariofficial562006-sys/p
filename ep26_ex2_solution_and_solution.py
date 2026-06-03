import time 
timestamp =time.strftime("%H,%M,%S")
# print(timestamp)
# timestamp =time.strftime('%H')
# print(timestamp)
# timestamp =time.strftime('%M')
# print(timestamp)
# timestamp =time.strftime('%S')
# print(timestamp)

hour=int (time.strftime ('%H'))
hour =int (input ("Enter hour:" ))

print(hour)

if(hour>=0 and  hour<12):
    print("Good morning sir!")
else  :
    if(hour>=12 and hour<17):
      print("good afternoon sir!")
if(hour>=17 and  hour<0):
       print("Good night sir!")
