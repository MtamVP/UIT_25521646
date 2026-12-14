l=[]
tong=0
while True:
    n=eval(input('Nhập n (ấn 0 để thoát):'))
    if n!=0:
        l.append(n)
    else:
        break
print(l)
phan_tu=len(l)
print('Số phần tử của mảng là:',phan_tu)

while True:
    i=eval(input('Nhập i:'))
    j=eval(input('Nhập j:'))
    if i<j<phan_tu:
        break
    else:
        continue

for so in l:
    if j>=i:
        tong+=l[j-1]
        j=j-1
    else:
        break
print(tong)