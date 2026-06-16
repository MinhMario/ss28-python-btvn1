class BankAccount:
    bank_name = 'Vietcombank'
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self._account_number = account_number
        self._account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, value):
        if not value.strip():
            print('Tên tài khoản không được để trống')
            return
        self._account_name = value.strip().upper()

    @staticmethod
    def validate_account(account_number):
        if len(account_number) != 10 or not account_number.isdigit():
            return False
        return True

    @classmethod
    def update_transaction_fee(cls, new_fee):
        try:
            new_fee = int(new_fee)
        except ValueError:
            print('Phí giao dịch phải là số nguyên')
            return
        if new_fee <= 0:
            print('Phí giao dịch không được âm')
            print(f'Phí giao dịch hiện tại vẫn là {cls.transaction_fee:,} VND')
            return
        cls.transaction_fee = new_fee
        print(f'Đã cập nhật phí giao dịch toàn hệ thống thành {cls.transaction_fee:,} VND')

    def deposit(self, amount):
        if amount <= 0:
            print('Số tiền giao dịch phải lớn hơn 0')
            return
        self.__balance += amount
        print(f'Nạp tiền thành công: +{amount:,} VND')
        print(f'Số dư mới: {self.__balance:,} VND')

    def withdraw(self, amount):
        if amount <= 0:
            print('Số tiền giao dịch phải lớn hơn 0')
            return
        if self.__balance < amount + BankAccount.transaction_fee:
            print('Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch')
            print(f'Số dư mới: {self.__balance:,} VND')
            return
        self.__balance -= amount + BankAccount.transaction_fee
        print(f'Rút tiền thành công: -{amount:,} VND')
        print(f'Phí giao dịch: {BankAccount.transaction_fee:,} VND')
        print(f'Số dư mới: {self.__balance:,} VND')

    def display_info(self):
        print(f'Ngân hàng: {BankAccount.bank_name}')
        print(f'Số tài khoản: {self._account_number}')
        print(f'Chủ tài khoản: {self._account_name}')
        print(f'Số dư: {self.__balance:,} VND')


account_list = []
while True:
    print('''===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================''')
    choice = input('Chọn chức năng (1-6): ')
    match choice:
        case '1':
            print('--- MỞ TÀI KHOẢN MỚI ---')
            account_number = input('Nhập số tài khoản: ').strip()
            if not BankAccount.validate_account(account_number):
                print('Số tài khoản không hợp lệ (phải đủ 10 chữ số).')
                continue
            account_name = input('Nhập tên chủ tài khoản: ').strip()
            account_list.append(BankAccount(account_number, account_name))
            print('Mở tài khoản thành công!')

        case '2':
            print('--- THÔNG TIN TÀI KHOẢN ---')
            if not account_list:
                print('Hệ thống chưa có thông tin tài khoản')
                continue
            account_list[0].display_info()

        case '3':
            print('--- GIAO DỊCH NẠP / RÚT TIỀN ---')
            if not account_list:
                print('Hệ thống chưa có thông tin tài khoản')
                continue
            print('1. Nạp tiền\n2. Rút tiền')
            trans_choice = input('Chọn loại giao dịch (1-2): ').strip()
            try:
                amount = int(input('Nhập số tiền giao dịch: ').strip())
            except ValueError:
                print('Số tiền không hợp lệ')
                continue
            match trans_choice:
                case '1':
                    account_list[0].deposit(amount)
                case '2':
                    account_list[0].withdraw(amount)
                case _:
                    print('Lựa chọn không hợp lệ')

        case '4':
            print('--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---')
            if not account_list:
                print('Hệ thống chưa có thông tin tài khoản')
                continue
            new_name = input('Nhập tên mới: ')
            old_name = account_list[0].account_name
            account_list[0].account_name = new_name
            if account_list[0].account_name != old_name:
                print(f'Cập nhật thành công. Tên mới: {account_list[0].account_name}')

        case '5':
            print('--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---')
            print(f'Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND')
            new_fee = input('Nhập phí giao dịch mới: ').strip()
            BankAccount.update_transaction_fee(new_fee)

        case '6':
            print('Cảm ơn bạn đã sử dụng Vietcombank Digibank!')
            break

        case _:
            print('Lựa chọn không hợp lệ, vui lòng chọn từ 1-6')