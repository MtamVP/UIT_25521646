a=eval(input('Nhập cạnh a:'))
b=eval(input('Nhập cạnh b:'))
c=eval(input('Nhập cạnh c:'))
if a==b or b==c or a==c:
    print('Đây là tam giác cân')
elif a>b and a>c and (a**2==b**2+c**2):
    print('Đây là tam giác vuông')
elif b>a and b>c and (b**2==a**2+c**2):
    print('Đây là tam giác vuông')
elif c>a and c>b and (c**2==b**2+a**2):
    print('Đây là tam giác vuông')
elif (a==b or b==c or a==c) and a>b and a>c and (a**2==b**2+c**2):
    print('Đây là tam giác vuông cân')
elif (a==b or b==c or a==c) and b>a and b>c and (b**2==a**2+c**2):
    print('Đây là tam giác vuông cân')
elif (a==b or b==c or a==c) and c>a and c>b and (c**2==b**2+a**2):
    print('Đây là tam giác vuông cân')
