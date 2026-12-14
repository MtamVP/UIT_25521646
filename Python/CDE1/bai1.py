n=int(input('Nhập số nguyên dương n:'))
s=0
v=0
for i in range(1,n+1):
    if i%2!=0:
        s-=i
    elif i%2==0:
        v+=i
print(s+v)