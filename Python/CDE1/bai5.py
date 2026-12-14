n = int(input('Nhập số nguyên không âm: '))
s = ''
if n == 0:
    s = '0'
else:
    while n > 0:
        if n % 2 == 0:
            s+='0'
        else:
            s+='1'      
        n//=2
print('Số nhị phân của số đã nhập là:', s)