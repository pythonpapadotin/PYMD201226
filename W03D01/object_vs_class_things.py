class InvalidAmount(Exception):
    pass


class HighValueTxnNotAllowed(Exception):
    pass


class BankAccount:
    name_of_bank = "State Bank of India"  # class attribute
    Account_Number_Count = 10025  # class attribute

    # object method
    def get_details(self):
        return f"{self.name} {self.account_number} {self.name_of_bank}" \
               f" Bank Balance {self.balance}"

    # object method (if you don't have any @)
    def __init__(self, name, dob, id_number):
        self.name = name
        self.date_of_birth = dob
        self.unique_id = id_number
        self.account_number = BankAccount.get_next_account_number()
        self.balance = 0
        self.buffer_amount = 0
        # name, date_of_birth, unique_id, account_number, balance
        # are object attributes

    def set_buffer_amount(self, amount):
        self.buffer_amount = amount

    def deposit(self, amount):
        self.balance = self.balance + amount

    @classmethod
    def get_next_account_number(cls):
        current_acct_number = cls.Account_Number_Count
        cls.Account_Number_Count = current_acct_number + 1
        return current_acct_number

    @classmethod
    def get_name_of_bank(cls):
        return cls.name_of_bank

    @staticmethod
    def get_allowed_withdraw_balance(balance, percent, buffer_amount):
        amount_to_be_included = balance - buffer_amount
        allowed_withdraw_balance = (percent/100)*amount_to_be_included
        return allowed_withdraw_balance

    def withdraw(self, amount):
        if amount <= 0:
            raise InvalidAmount("Amount should be >= 0")
        allowed_withdraw_balance = \
            BankAccount.get_allowed_withdraw_balance(self.balance,
                                                    90,
                                                    self.buffer_amount)

        if amount > allowed_withdraw_balance:
            raise HighValueTxnNotAllowed("You are not allowed to"
                                         "witdraw this much high value!")

        self.balance = self.balance - amount
        return 'Success'


ram_singh_bank_account = BankAccount("Ram Singh", "01/01/2001",
                                     "ASWE456")

print(ram_singh_bank_account.get_details())

lincon_bank_account = BankAccount("Lincon Fotso", "02/02/2002",
                                  "WUH45983")

print(lincon_bank_account.get_details())


# Object method exists to access and update object attributes

# class method exists to access and update class attributes

# object attributes is different for different objects.
# class attributes is same for all objects

ram_singh_bank_account.deposit(10000)

ram_singh_bank_account.withdraw(99)

print(ram_singh_bank_account.get_details())

result = BankAccount.get_allowed_withdraw_balance(10000, 90, 10)

print(result)
