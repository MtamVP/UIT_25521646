t = int(input('Nhập lượt t:'))
for i in range(t):
    n, c = map(int, input('Nhập số n (túi rác) và c (khối lượng rác):').split())
    while True:
            a = list(map(int, input('Nhập khối lượng rác trong từng túi: ').split()))
            if len(a) != n:
                print('Số lượng túi rác không đúng.')
                continue
            else:
                break
    coins = 0
    for _ in range(n):
        a.sort(reverse=True)

        const = -1
        for j in range(0,len(a)):
            if a[j] <= c:
                const = j
                break

        if const != -1:
            a.pop(const)
        else:
            coins += 1
            a.pop(0)

        a = [k * 2 for k in a]

    print(coins)