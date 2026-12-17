t=int(input())
for i in range(t):
    n,x=map(int, input().split())
    a=list(map(int, input().split()))
    m=0
    b=0      
    c=0       
    d=[]
    for j in a:
        m=max(m,j)
        b+=m
        c+=max(x,m)
        d.append(max(x+c,b+m))
    print(*d)
