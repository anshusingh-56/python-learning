# Access Modifiers
# Public, Protected and Private

class Account:

    def __init__(self, accno, name, balance):
        self.accno = accno
        self._name = name
        self.__balance = balance

    def show(self):
        print("Account Number:", self.accno)       # Public
        print("Account Holder:", self._name)       # Protected
        print("Balance:", self.__balance)          # Private


a1 = Account(1234, "Anshu", 4500)

# Accessing attributes
print(a1.accno)
print(a1._name)

# Private attribute is not directly accessible
# print(a1.__balance)

a1.show()
