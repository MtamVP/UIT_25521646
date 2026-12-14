def factorial(n):
    if n%2!=0:
        fac=1
        for i in range(1,n+1):
            if i%2!=0:
                fac=fac*i
    elif n%2==0:
        fac=1
        for i in range (2,n+1):
            if i%2==0:
                fac=fac*i
    return fac

n=int(input('Nhập n:'))
print(factorial(n))