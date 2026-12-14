n = int(input('Nhập n:'))
p_total = 0
b_total = 0
for _ in range(n):
    s = input('Nhập b hoặc p và số lượng:')
    i = s[0]
    if i == 'p':
        p = int(s[2:].strip())
        p_total += p
    else:
        
        b = int(s[2:].strip())
        b_total += b
        k = p_total-b_total
        if k > 0:
            print('No')
            p_total = k
        else:
            print('Yes')
            b_total = 0