class BankAccount:

    def __init__(self, owner, balance, is_active=True):
        self.owner = owner
        self.is_active = is_active
        self._balance = 0
        self._history = []
        self.balance = balance

    @property
    def balance(self):
        return self._balance

    @balance.setter
    def balance(self, value):

        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if value < 0:
            raise ValueError("موجودی نمی‌تواند منفی باشد")

        self._balance = value

    def deposit(self, amount):

        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if amount <= 0:
            raise ValueError("مبلغ واریزی باید مثبت باشد")

        self.balance = self.balance + amount

        self._history.append(f"واریز: {amount}")

    def withdraw(self, amount):

        if not self.is_active:
            raise ValueError("حساب مسدود است")

        if amount <= 0:
            raise ValueError("مبلغ برداشت باید مثبت باشد")

        if amount > self.balance:
            raise ValueError("موجودی کافی نیست")

        self.balance = self.balance - amount

        self._history.append(f"برداشت: {amount}")

    @property
    def history(self):
        return self._history.copy()

    def __len__(self):
        return len(self._history)

    def __getitem__(self, index):
        return self._history[index]

    def __str__(self):
        return f"حساب {self.owner} | موجودی: {self.balance} تومان"

    def __repr__(self):
        return f"BankAccount({self.owner!r}, {self.balance!r})"

    def __eq__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance == other.balance

    def __lt__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        return self.balance < other.balance

    def __add__(self, other):

        if not isinstance(other, BankAccount):
            return NotImplemented

        new_owner = f"{self.owner} و {other.owner}"
        new_balance = self.balance + other.balance

        return BankAccount(new_owner, new_balance)

    def __iadd__(self, amount):
        self.deposit(amount)
        return self

    def close_account(self):
        self.is_active = False

    def __float__(self):
        return float(self.balance)

    def __bool__(self):
        return self.is_active and self.balance > 0


def main():

    print(f"===== سیستم مدیریت حساب بانکی =====")

    account = BankAccount("علی", 5000)

    print(f"\nاطلاعات حساب اول:")
    print(f"{account}")

    print(f"\nعملیات واریز وجه:")

    try:
        account.deposit(2000)
        print(f"مبلغ ۲۰۰۰ تومان با موفقیت واریز شد.")

    except ValueError as e:
        print(f"خطا: {e}")

    print(f"\nعملیات برداشت وجه:")

    try:
        account.withdraw(1000)
        print(f"مبلغ ۱۰۰۰ تومان با موفقیت برداشت شد.")

    except ValueError as e:
        print(f"خطا: {e}")

    print(f"\nتاریخچه تراکنش‌ها:")
    print(f"{account.history}")

    print(f"\nتعداد تراکنش‌ها:")
    print(f"{len(account)}")

    print(f"\nآزمایش موجودی منفی:")

    try:
        account.balance = -500

    except ValueError as e:
        print(f"خطا: {e}")

    acc2 = BankAccount("رضا", 3000)

    print(f"\nاطلاعات حساب دوم:")
    print(f"{acc2}")

    print(f"\nمقایسه دو حساب:")
    print(f"آیا موجودی دو حساب برابر است؟ {account == acc2}")
    print(f"آیا موجودی حساب اول بیشتر است؟ {account > acc2}")

    print(f"\nجمع دو حساب:")

    acc3 = account + acc2
    print(f"{acc3}")

    print(f"\nآزمایش عملگر +=:")

    acc2 += 1000
    print(f"{acc2}")

    print(f"\nغیرفعال کردن حساب اول:")

    account.close_account()

    try:
        account.deposit(500)

    except ValueError as e:
        print(f"خطا: {e}")

    print(f"\nتبدیل موجودی به عدد اعشاری:")
    print(f"{float(account)}")

    print(f"\nبررسی وضعیت حساب:")

    if account:
        print(f"حساب فعال است و موجودی دارد.")

    else:
        print(f"حساب غیرفعال است یا موجودی ندارد.")

    print(f"\nاطلاعات نهایی حساب:")
    print(f"{account}")

    print(f"\n===== پایان برنامه =====")


if __name__ == "__main__":
    main()
