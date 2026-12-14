def giao_hang_interactive():
    """
    Tính tổng quãng đường giao hàng dựa trên dữ liệu nhập từ người dùng.
    Người dùng sẽ nhập N, M, sau đó là N cặp (a, b) cho các đơn hàng.
    """
    try:
        # Nhập N và M từ người dùng
        # N: số lượng đơn hàng
        # M: (giá trị này không được sử dụng trong logic hiện tại, nhưng vẫn giữ để phù hợp với định dạng đầu vào gốc)
        N, M = map(int, input("Nhập N và M (cách nhau bởi dấu cách): ").split())

        orders = []
        print(f"Nhập {N} đơn hàng, mỗi đơn hàng là một cặp a b (cách nhau bởi dấu cách):")
        for i in range(N):
            # Nhập mỗi cặp a, b từ người dùng
            a, b = map(int, input(f"Đơn hàng {i+1}: ").split())
            orders.append((a, b))

        pos = 0  # Vị trí hiện tại của người giao hàng, bắt đầu từ 0
        total_distance = 0 # Tổng quãng đường đã đi

        # Duyệt qua từng đơn hàng để tính quãng đường
        for a, b in orders:
            # Quãng đường từ vị trí hiện tại đến điểm lấy hàng (a)
            total_distance += abs(pos - a)
            # Quãng đường từ điểm lấy hàng (a) đến điểm giao hàng (b)
            total_distance += abs(a - b)
            # Cập nhật vị trí hiện tại của người giao hàng sau khi giao xong đơn hàng
            pos = b

        # In tổng quãng đường ra màn hình
        print(f"Tổng quãng đường giao hàng là: {total_distance}")

    except ValueError:
        print("Lỗi: Đầu vào không hợp lệ. Vui lòng nhập các số nguyên.")
    except Exception as e:
        print(f"Có lỗi xảy ra: {e}")

# Gọi hàm để chạy chương trình
giao_hang_interactive()
