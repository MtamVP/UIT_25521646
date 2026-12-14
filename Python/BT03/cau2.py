import math
def ptich(n):
    l=[]
    for i in range(2,int(math.sqrt(n))):
        while n%i==0:
            l.append(i)
            n/=i
    if n>1:
        l.append(n)
    return sum(l)
while True:
    n=int(input("Nhập số nguyên nhỏ hơn 100:"))
    if n>=100:
        print('Vui lòng nhập số nguyên dương nhỏ hơn 100!')
        continue
    else:
        print(ptich(n))
        break
