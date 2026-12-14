T=eval(input('Nhập số tiền muốn rút:'))
a=int(T/100)
b=int((T-a*100)/20)
c=int((T-a*100-b*20)/5)
d=int((T-a*100-b*20-c*5))
if T%100==0:
    print('Mệnh giá ít nhất có thể rút là:',a,'tờ 100')
elif (T%100)!=0 and (T-a*100)%20==0:
    print('Mệnh giá ít nhất có thể rút là:', a,'tờ 100 và',b,'tờ 20')
elif (T-a*100)%20!=0 and (T-a*100-b*20)%5==0:
    print('Mệnh giá ít nhất có thể rút là:', a,'tờ 100 và',b,'tờ 20',c,'tờ 5')
elif (T-a*100-b*20)%5!=0 and (T-a*100-b*20-c*5)%1==0:
    print('Mệnh giá ít nhất có thể rút là:', a,'tờ 100 và',b,'tờ 20',c,'tờ 5',d,'tờ 1')
