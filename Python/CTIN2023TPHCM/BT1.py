p=[]
k=[]
v=[]
while True:
    n=int(input('Nhập n:'))
    if n!=0:
        p.append(n)
        N=len(p)
        Y=0
        for i in range(1,N):
            A=p[i]//10
            X=p[i]%10
            Y+=pow(A,X)
            k.append(A)
            v.append(X)
    else:
        break
print(Y)