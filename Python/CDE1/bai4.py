while True:
    t=int(input('Nhập tháng:'))
    n=int(input('Nhập năm:'))
    if t<0 or n<0:
        print('Vui lòng nhập lại!')
    else:
        if n%4==0:
            if t==2:
                print('Tháng',t,'Năm',n,'có 29 ngày')
            elif t==7 or t==8 or t==3 or t==1 or t==5 or t==10:
                print('Tháng',t,'Năm',n,'có 31 ngày')
            else:
                print('Tháng',t,'Năm',n,'có 30 ngày')
        else:
            if t==2:
                print('Tháng',t,'Năm',n,'có 28 ngày')
            elif t==7 or t==8 or t==3 or t==1 or t==5 or t==10:
                print('Tháng',t,'Năm',n,'có 31 ngày')
            else:
                print('Tháng',t,'Năm',n,'có 30 ngày')
        break