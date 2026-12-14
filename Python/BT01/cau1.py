a=int(input('Nhập vào số nguyên dương a:'))
b=int(input('Nhập vào số nguyên dương b:'))
while (a<100 or a>999) or (b<100 or b>999):
    print('Vui lòng nhập lại!')
    a=int(input('Nhập vào số nguyên dương a:'))
    b=int(input('Nhập vào số nguyên dương b:'))
else:
    print('Phép nhân:',a,'x',b,'=',a*b)
    