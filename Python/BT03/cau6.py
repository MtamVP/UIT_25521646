def chia_tap_hop(n, k):
    """
    Tính số Stirling loại 2 S(n, k) sử dụng quy hoạch động.

    Args:
        n: Số phần tử.
        k: Số nhóm không rỗng.

    Returns:
        Số cách chia n phần tử thành k nhóm không rỗng.
    """
    # Xử lý các trường hợp biên
    if k < 0 or k > n:
        return 0
    if k == 0:
        return 1 if n == 0 else 0
    if k == n or k == 1:
        return 1

    # Khởi tạo bảng memoization
    # vk[i][j] sẽ lưu giá trị S(i, j)
    vk = [[0 for _ in range(k + 1)] for _ in range(n + 1)]

    # Điền vào các trường hợp cơ sở
    vk[0][0] = 1 # S(0, 0) = 1

    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            # Áp dụng công thức truy hồi
            vk[i][j] = j * vk[i-1][j] + vk[i-1][j-1]
            
    return vk[n][k]
n=int(input('Nhập n:'))
k=int(input('Nhập số nhóm không rỗng muốn chia:'))
print('Số cách chia tập hợp của',n,'phần tử sang',k,'nhóm không rỗng là:',chia_tap_hop(n,k))
# Ví dụ sử dụng:
# print(f"S(3, 2) = {stirling_second_kind(3, 2)}") # Kết quả: 3
# print(f"S(4, 2) = {stirling_second_kind(4, 2)}") # Kết quả: 7
# print(f"S(4, 3) = {stirling_second_kind(4, 3)}") # Kết quả: 6
# print(f"S(5, 3) = {stirling_second_kind(5, 3)}") # Kết quả: 25
# print(f"S(5, 0) = {stirling_second_kind(5, 0)}") # Kết quả: 0
# print(f"S(0, 0) = {stirling_second_kind(0, 0)}") # Kết quả: 1
# print(f"S(7, 4) = {stirling_second_kind(7, 4)}") # Kết quả: 350