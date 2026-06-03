# upper ,lowercassre,digit ,special
s=input("Enter a string:")
uc=lc=digit=special=0
for ch in s :
    if ch.isupper():
        uc+=1
    elif ch.islower():
        lc+=1
    elif ch.isdigit():
        digit+=1
    else:
        special+=1
        print("uppercase:",uc)
        print("lowercase:",lc)
        print("digit:",digit)
        print("special",special)