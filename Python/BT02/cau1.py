def perfect(n):
    tong=0
    for i in range(1,n):
        if n%i==0:
            tong+=i
    if tong==n:
        return True
    else:
        return False
n=int(input('Nhập n:'))
for n in range (1,n+1):
    if perfect(n):
        print(n)
        