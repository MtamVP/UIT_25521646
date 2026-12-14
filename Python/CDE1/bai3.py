a=int(input('Nhập a:'))
b=int(input('Nhập b:'))
if a%b==0:
    print(a)
elif a%b!=0:
    print(((a+b-1)//b)*b)