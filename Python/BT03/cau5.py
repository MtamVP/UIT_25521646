def palindrome(n):
    """Kiểm tra xem một số có phải là số palindrome hay không."""
    return str(n) == str(n)[::-1]

def dao_nguoc(n):
    """Đảo ngược một số và cộng nó với chính nó."""
    return n + int(str(n)[::-1])

def lap_lai(n):
    """
    Tìm số palindrome và số lần lặp bằng cách đảo ngược và cộng.
    Args:
        n: Số nguyên ban đầu.
    Returns:
        Một tuple chứa (số lần lặp, số palindrome cuối cùng),
        hoặc None nếu không tìm thấy sau 1000 bước.
    """
    solap = 0
    current_number = n

    while not palindrome(current_number):
        if solap >= 1000:
            print(f"Không tìm thấy số palindrome sau 1000 bước cho số {n}")
            return None
        current_number = dao_nguoc(current_number)
        solap += 1
    return solap, current_number

so_ban_dau=(int(input('Nhập số ban đầu:')))
result = lap_lai(so_ban_dau)

if result:
    solap, final_palindrome = result
    print(f"Số ban đầu: {so_ban_dau}")
    print(f"Số lần lặp: {solap}")
    print(f"Số palindrome cuối cùng: {final_palindrome}")
