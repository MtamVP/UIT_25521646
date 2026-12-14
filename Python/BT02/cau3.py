import math
def chinhphuong(n):
    for i in range(1, n):
        if i*i==n:
            return True
        else:
            i+=1
n=int(input('Nhập vào 1 số bất kỳ:'))
if chinhphuong(n)==True:
    print('Đây là số chính phương')
else:
    print('Đây không phải số chính phương')