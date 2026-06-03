# This code is used to take numbers from the user, store them in a tuple, and then display the sorted tuple.
try:
    t =tuple(map(int,input("enter tuple element seperated by space:").split()))
    sorted_t=tuple(sorted(t))
    print ("sorted tuple:",sorted_t)
except ValueError:
    print ("error:enter only integers!")