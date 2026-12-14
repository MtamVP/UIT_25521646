T=eval(input('Nhập số tiền cần:'))
S=eval(input('Nhập số tiền gửi ban đầu:'))
P=eval(input('Nhập lãi suất:'))
import math
print('Số năm cần gửi tiết kiệm:',math.log(T/S,1+P/100))