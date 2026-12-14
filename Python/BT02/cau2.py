def snto(n):
    for i in range(2,n+1):
        if i%2==0 or i%3==0 or i%5==0 or i%7==0:
            i+=1
    if i==n:
        return True
    else: return False
n=int(input('Nhập n:'))
for n in range(2,n+1):
    if snto(n):
        print(n)
    elif n==2 or n==3 or n==5 or n==7:
        print(n)