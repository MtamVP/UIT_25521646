def can_mine_all(X, R, K):
    """
    Kiểm tra xem có thể đào hết tất cả các mỏ vàng với lực đập R và tối đa K lần đập hay không.

    Args:
        X (list): Danh sách các vị trí mỏ vàng đã được sắp xếp.
        R (int): Lực đập (bán kính ảnh hưởng).
        K (int): Số lần đập tối đa cho phép.

    Returns:
        bool: True nếu có thể đào hết tất cả mỏ vàng, False nếu không.
    """
    N_mines = len(X)  # Số lượng mỏ vàng
    i = 0             # Chỉ số của mỏ vàng hiện tại đang xét
    count = 0         # Số lần đập đã thực hiện

    # Tiếp tục nếu còn vàng chưa được đào và chưa vượt quá K lần đập
    while i < N_mines and count < K:
        # Để bao phủ mỏ vàng X[i] và tối đa hóa số vàng tiếp theo,
        # ta chọn vị trí đập (tâm) sao cho X[i] là điểm tận cùng bên trái của vùng ảnh hưởng.
        # Vùng ảnh hưởng của một cú đập tại 'center' với lực 'R' là [center - R, center + R].
        # Ta muốn X[i] = center - R => center = X[i] + R.
        center_of_impact = X[i] + R  # Vị trí đặt tâm đập
        max_reach = center_of_impact + R # Điểm xa nhất về bên phải có thể đạt tới (X[i] + 2R)

        count += 1 # Tăng số lần đập

        # Bỏ qua tất cả mỏ vàng nằm trong vùng đập này
        # Mỏ vàng X[j] được bao phủ nếu X[j] <= max_reach
        while i < N_mines and X[i] <= max_reach:
            i += 1

    # Trả về True nếu tất cả vàng đã được đào (i đạt đến N_mines)
    # và số lần đập không vượt quá K.
    return i == N_mines

def tim_luc_dap_nho_nhat_interactive():
    """
    Tìm lực đập R nhỏ nhất để có thể đào hết tất cả các mỏ vàng
    với số lần đập tối đa K, nhận dữ liệu từ người dùng.
    """
    try:
        # Nhập N (số lượng mỏ vàng) và K (số lần đập tối đa) từ người dùng
        N, K = map(int, input("Nhập N (số lượng mỏ vàng) và K (số lần đập tối đa), cách nhau bởi dấu cách: ").split())

        positions = []
        print(f"Nhập {N} vị trí mỏ vàng (mỗi vị trí trên một dòng):")
        for _ in range(N):
            # Nhập vị trí của từng mỏ vàng
            positions.append(int(input()))

        X = sorted(positions) # Sắp xếp các vị trí vàng để thuật toán hoạt động đúng

        # Thiết lập phạm vi tìm kiếm cho R
        # R có thể từ 0 đến một giá trị lớn (ví dụ: 2 * 10^9, đủ lớn cho các vị trí mỏ vàng)
        left = 0
        right = 2 * (10**9) # Giới hạn trên đủ lớn cho X[i] + R
        answer = right      # Khởi tạo câu trả lời với giá trị lớn nhất có thể

        # Sử dụng tìm kiếm nhị phân để tìm R nhỏ nhất
        while left <= right:
            mid = (left + right) // 2 # Giá trị R thử nghiệm
            if can_mine_all(X, mid, K):
                # Nếu có thể đào hết với R = mid, thử giảm R
                answer = mid
                right = mid - 1
            else:
                # Nếu không thể đào hết, cần tăng R
                left = mid + 1

        # In kết quả lực đập nhỏ nhất ra màn hình
        print(f"Lực đập R nhỏ nhất cần thiết là: {answer}")

    except ValueError:
        print("Lỗi: Đầu vào không hợp lệ. Vui lòng nhập các số nguyên.")
    except Exception as e:
        print(f"Có lỗi xảy ra: {e}")

# Gọi hàm để chạy chương trình
tim_luc_dap_nho_nhat_interactive()
