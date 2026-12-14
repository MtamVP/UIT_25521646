import math
def ptich(n):
    l=[]
    for i in range(2,int(math.sqrt(n))):
        while n%i==0:
            l.append(i)
            n/=i
    if n>1:
        l.append(n)
    for sngto in l:
        if l.count(sngto)>=2:
            l.remove(sngto)
    return sum(l)
while True:
    n=int(input("Nhập số nguyên nhỏ hơn 100:"))
    if n>=10**6:
        print('Vui lòng nhập số nguyên dương nhỏ hơn 10^6!')
        continue
    else:
        print(ptich(n))
        break
