n, m = map(int, input("Nhập n và m (cách nhau bởi dấu cách): ").split())
ans=-1
min_buoc=(n+1)//2
for i in range(min_buoc,n+1):
    i+=1
    if i%m==0:
        ans=i
        break
print(ans)