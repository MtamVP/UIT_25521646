a=int(input("Nhập số nguyên dương nhỏ hơn 1000:"))
while a>1000:
    print('Vui lòng nhập lại!')
    a=int(input("Nhập số nguyên dương nhỏ hơn 1000:"))
else:
    if a==1:
        print('I')
    elif a==5:
        print('V')
    elif a==10:
        print('X')
    else:
        print