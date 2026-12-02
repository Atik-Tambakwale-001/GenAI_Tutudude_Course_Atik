from abc import ABC, abstractmethod
# create Payment Class using Abstract Base Class
class Payment(ABC):

    # Defined abstract method process_payment() of abstract Payment Class
    @abstractmethod
    def process_payment(self,amount):
        pass

# create CreditsCardPayment class inherited Payment Abstract Class
class CreditsCardPayment(Payment):
    # override process_payment() method of CreditCardPayment Class 
    def process_payment(self,amount):
        return f"{amount} Payment Done using Credits Card"

# create UPIPayment class inherited Payment Abstract Class
class UPIPayment(Payment):
    # override process_payment() method of UPIPayment Class
    def process_payment(self,amount):
        return f"{amount} Payment Done using PhonePe UPI"

# create CreditsCardPayment class object and calling process_payment() method
creditcard = CreditsCardPayment()
print(creditcard.process_payment(1000))

# create UPIPayment class object and calling process_payment() method
upi= UPIPayment()
print(upi.process_payment(500))