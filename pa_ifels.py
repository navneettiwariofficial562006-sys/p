#Tradeing


stock=str(input("enter the of stock:"))#name of the stock
cp=float(input("current price:"))#current price of stock 
pdp1=float(input("d1:"))#previous day price  1 #event #change in %
pdp2=float(input("d2:"))#previous day price 2#event#change in %
pdp3=float(input("d3:"))#previous day price 3 #event#change in %
pdp4=float(input("d4:"))#previous day price 4 #event#change in %
pdp5=float(input("d5:"))#previous day price 5#event#change in %

pwp1=float(input("w1:"))#previous  week price 1#event#change in %
pwp2=float(input("w2:"))#previous week price 2#event#change in %
pwp3=float(input("w3:"))#previous week price 3#event#change in %

pmp1=float(input("m1"))#previous month price 1#event#change in %
pmp2=float(input("m2:"))#previous month price 2#event#change in %
pmp3=float(input("m3:"))#previous  month price 3#event#change in %
pmp4=float(input("m4:"))#previous  month price 4#event#change in %
pmp5=float(input("m5:"))#previous  month price 5#event#change in %
pmp6=float(input("m6:"))#previous  month price 6#event#change in %

pyp1=float(input("y1:"))#previous  year price 1#event#change in %
pyp2=float(input("y2:"))#previous  year price 2#event#change in %
pyp3=float(input("y3:"))#previous   year price 3#event#change in %

#for future predition

#take avg (pdp)

avgd=((100*(pdp1+pdp2+pdp3+pdp4+pdp5)/cp)-500)
print(avgd)
if (avgd>=4):
    print('better')
elif(4>avgd>=2):
    print ("good")
elif (2>avgd>=0):
    print("ok ,still ivestible")
else:
    print("think before investing")
 
 


#take avg (pwp)

avgw=(100*(pwp1+pwp2+pwp3)/cp)-300
print(avgw)
if (avgw>=6):
    print('better')
elif(6>avgw>=3):
    print ("good")
elif (3>avgw>=1):
    print("ok ,still ivestible")
else:
    print("think before investing")
 

#take avg (pmp)

avgm=(100*(pmp1+pmp2+pdp3+pmp4+pmp5+pmp6)/cp)-600
print(avgm)

if (avgm>=20):
    print('better')
elif(20>avgm>=10):
    print ("good")
elif (10>avgm>=5):
    print("ok ,still ivestible")
else:
    print("think before investing")
 


#take avg (pyp)

avgy=(100*(pyp1+pyp2+pyp3)/cp)-300
print(avgy)
if (avgy>=100):
    print('better')
elif(100>avgy>=50):
    print ("good")
elif (75>avgy>=25):
    print("ok ,still ivestible")
else:
    print("think before investing")
    
    #overall
 
# if("three time better"):
#      print('risk min')
# elif("two time better,one time good"):
#     print("risk normal")
# else:
#       print("risky")

 

 




 



