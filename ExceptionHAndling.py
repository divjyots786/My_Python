# def divide(a , b): 
#     try:
#          result = a / b
#     except ZeroDivisionError:
#            print("Cannot decide by zero!")
#            return None
#     except TypeError:
#         print("Invaild operand types!")
#         return None
#     else : 
#          # Runs ONLY if no exception occured
#          print("Division Successfull!")
#          return result
#     finally:
#          #ALWAYS runs, regardless of exception
#          print("Operation Complete.")

# print(divide(10,3)) #sucess case
# print()
# print(divide(10,0)) #Error case




# Raising Exceptions
# def set_age(age): 
#     if not isinstance(age, int):
#          raise TypeError("Age must be an integer!")
#     if age < 0 or age >150:
#          raise ValueError("Age must be between 0 and 150!")
#     return age

# try:
#      set_age(15)
# except ValueError as e:
#      print(f"Caught: {e}")  ## Caught: Age must be between 0 and 150!
# else:
#      print("Successfull")



# User-Defined Exceptions

# class InsufficientFundsError(Exception):
#     def __init__(self,balance,amount):
#         self.balance = balance
#         self.amount= amount
#         super().__init__(
#             f"Cannot withdraw {amount}. Balance is only{balance}"
#         )

# class NegativeAmountError(Exception):
#     pass

# class BankAccount:
#     def __init__(self,balance=0):
#         self.balance = balance

#     def withdraw(self,amount):
#         if amount <0:
#            raise NegativeAmountError("Amount cannot be negative!")
#         if amount > self.balance:
#             raise InsufficientFundsError(self.balance,amount)
#         self.balance -= amount
#         return self.balance
    
# #usage

# account = BankAccount(500)
# try:
#     account.withdraw(700)
# except InsufficientFundsError as e:
   
#  print(e) # Cannot withdraw 700. Balance is only 500.