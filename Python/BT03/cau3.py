n=[int(i) for i in input('Nhập dãy số:').split()]
l=[1]*len(n)
for i in range(1, len(n)):
    for k in range(0,i):
        if n[i]>n[k]:
            l[i]=max(l[i],l[k]+1)
print(max(l))
print(l)