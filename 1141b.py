def prm(n):
    p,d=set(),2
    while d*d<=n:
        if n%d==0:
            p.add(d)
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        p.add(n)
    return p

def v(n,p):
    k=0
    while n%p==0:
        n//=p
        k+=1
    return k

for i in range(int(input())):
    a,b=map(int,input().split())
    if a==b:
        print(-1)
        continue
    print(min(p**(min(v(a,p),v(b,p))+1)
              for p in prm(a)|prm(b)
              if v(a,p)!=v(b,p)))
