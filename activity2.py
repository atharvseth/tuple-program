def palind(r):
    e = len(r) -1
    s = 0
    while(s<e):
        if (r[s]!=r[e]):
            return True
        s+=1
        e-=1
    return True
r = (1,2,3,4,5,1)

if (palind(r)):
    print("the tuple is flip flop")

else:
    print("the tuple is not flip flop")