import math

def min_coins(coins, sluong):
    """
    Tìm số lượng đồng tiền ít nhất cần để đổi được số tiền n.

    Args:
        coins: Danh sách các mệnh giá đồng tiền có sẵn (ví dụ: [1, 3, 4]).
        amount: Số tiền cần đổi.

    Returns:
        Số lượng đồng tiền ít nhất, hoặc -1 nếu không thể đổi được.
    """
    # Khởi tạo mảng dp. dp[i] sẽ lưu số đồng tiền ít nhất để đổi số tiền i.
    # Kích thước là (amount + 1) vì chúng ta cần chỉ số từ 0 đến amount.
    # Gán giá trị ban đầu là vô cùng (hoặc một số rất lớn) cho tất cả các số tiền > 0.
    dp = [math.inf] * (sluong + 1)

    # Base case: Cần 0 đồng tiền để đổi số tiền 0.
    dp[0] = 0

    # Duyệt qua từng số tiền từ 1 đến 'amount'
    for i in range(1, sluong + 1):
        # Với mỗi số tiền 'i', duyệt qua từng mệnh giá đồng tiền 'coin'
        for coin in coins:
            # Nếu số tiền hiện tại 'i' lớn hơn hoặc bằng mệnh giá 'coin'
            # (tức là có thể sử dụng đồng tiền này)
            if i >= coin:
                # Cập nhật dp[i] bằng giá trị nhỏ nhất giữa:
                # 1. Giá trị hiện tại của dp[i] (chưa sử dụng đồng tiền 'coin' này)
                # 2. dp[i - coin] + 1 (số đồng tiền tối thiểu để đổi 'i - coin' cộng thêm 1 đồng 'coin' này)
                dp[i] = min(dp[i], dp[i - coin] + 1)
    
    # Nếu dp[amount] vẫn là vô cùng, có nghĩa là không thể đổi được số tiền này.
    if dp[sluong] == math.inf:
        return -1
    else:
        return dp[sluong]

# Ví dụ sử dụng:
menh_gia = [1, 3, 4]
n=int(input('Nhập số tiền muốn đổi:'))
result = min_coins(menh_gia, n)
print(f"Số đồng tiền ít nhất để đổi {n} với các mệnh giá {menh_gia} là: {result}") 

