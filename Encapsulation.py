class BankAccount:
    def __init__(self,owner,balance=0):
        self.owner=owner  #Public
        self.__balance = balance #private(name-mangled)

    @property
    def balance(self):
        """Getter for balance."""
        return self.__balance
    
    