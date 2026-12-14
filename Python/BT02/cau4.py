def ucln(a,b):
    if a*b==0:
        return a+b
    elif a>b:
        return ucln(a-b,b)
    else:
        return ucln(a,b-a)
a=int(input('Nhập a:'))
b=int(input('Nhập b:'))
print('Ước chung lớn nhất:',ucln(a,b))
print('Bội chung nhỏ nhất:', a*b/ucln(a,b))
