atm_vault_balance = 50000000
user_account_balance = 10000000


def display_balances():
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    global user_account_balance, atm_vault_balance

    if amount <= 0:
        print("Số tiền không hợp lệ.")
        return False

    user_account_balance += amount
    atm_vault_balance += amount
    print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
    return True


def check_withdrawal_rules(amount):
    fee = 1100
    total_deduction = amount + fee

    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS", 0, 0
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH", 0, 0
    return "OK", total_deduction, amount


def execute_withdrawal(total_deduction, amount_to_dispense):
    global user_account_balance, atm_vault_balance

    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    print(f"Giao dịch đang xử lý...")
    print(f"Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def main():
    while True:
        print("\n============= SMART ATM =============")
        print("1. Xem số dư")
        print("2. Nạp tiền")
        print("3. Rút tiền")
        print("4. Kết thúc giao dịch")
        print("=====================================")
        choice = input("Vui lòng chọn giao dịch (1-4): ").strip()

        if choice == "1":
            display_balances()

        elif choice == "2":
            print("--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
            except ValueError:
                print("Số tiền không hợp lệ.")
                continue
            if amount <= 0:
                print("Số tiền không hợp lệ.")
            else:
                deposit_money(amount)

        elif choice == "3":
            print("--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
            except ValueError:
                print("Số tiền không hợp lệ.")
                continue
            if amount <= 0:
                print("Số tiền không hợp lệ.")
                continue
            if amount % 50000 != 0:
                print("Số tiền rút phải là bội số của 50,000.")
                continue
            status, total_deduction, amount_to_dispense = check_withdrawal_rules(amount)
            if status == "INSUFFICIENT_FUNDS":
                print("Giao dịch thất bại: Số dư tài khoản không đủ.")
            elif status == "ATM_OUT_OF_CASH":
                print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
            else:
                execute_withdrawal(total_deduction, amount_to_dispense)

        elif choice == "4":
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")


main()