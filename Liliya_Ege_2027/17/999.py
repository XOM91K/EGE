l=[int(x) for x in open('999.txt')]
sm=[]
ct=0
mn=min([d for d in l if d%3==0])
mx =max([d for d in l if d%10==3])
for i in range(len(l)-1):
    a=l[i]
    b=l[i+1]
    if (mn<=a<=mx) != (mn<=b<=mx):
        sm.append(a*a+b*b)
        ct+=1
print(ct,min(sm))
