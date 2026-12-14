import math
a=int(input('Nhập a:'))
b=int(input('Nhập b:'))
c=int(input('Nhập c:'))


p=b-(a**2)/3
q=c+((2*a**3)-(9*a*b))/27

delta=((q**2)/4)+((p**3)/27)

# u=((-q/2)+math.sqrt(delta))**(1/3)
# v=((-q/2)-math.sqrt(delta))**(1/3)

u1=((q/2)+math.sqrt(delta))**(1/3)
u2=((q/2)-math.sqrt(delta))**(1/3)
u3=((-q/2)+math.sqrt(delta))**(1/3)
u4=-((-q/2)-math.sqrt(delta))**(1/3)


# print(delta)
# if p==0 and q!=0:
#     print('Phương trình có nghiệm là:x=',((-q)**(1/3))-a/3)
# elif q==0 and p!=0:
#     print('Phương trình có nghiệm 1 là:x=',((0)-a/3))
#     print('Phương trình có nghiệm 2 là:x=',((-p)-a/3))

# if delta>0:
#     print('Phương trình có nghiệm thực duy nhất:x=',((((-q/2)+math.sqrt(delta))**(1/3))+(((-q/2)-math.sqrt(delta))**(1/3)))-a/3)
# elif delta==0:
#     print('Phương trình có 2 nghiệm thực')
#     print('Nghiệm kép:x=',(2*((-q/2)**(1/3)))-a/3)
#     print('Nghiệm đơn:x=',((q/2)**(1/3))-a/3)
# elif delta<0:
#     print('Phương trình có nghiệm phức')
#     print('Nghiệm thực duy nhất:x=',u+v)

print('Phương trình có nghiệm:',(p/(3*u1)-u1-a/3))
print('Phương trình có nghiệm:',(p/(3*u2)-u2-a/3))
print('Phương trình có nghiệm:',(p/(3*u3)-u3-a/3))
print('Phương trình có nghiệm:',(p/(3*u4)-u4-a/3))
