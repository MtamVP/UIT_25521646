def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
n=int(input("Nhập n: "))
k=int(input("Nhập k: "))
print('Tổ hợp chập k của n phần tử là:', factorial(n)//(factorial(k)*factorial(n-k)))