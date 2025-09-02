# The Strategy Pattern is a behavioral design pattern that lets you define a family of algorithms, put each of them in a separate class, and make them interchangeable at runtime without changing the client code.

# Why Use It?
# When you have multiple ways to perform a task, and you want to switch between them easily.

# When you want to avoid long if-else or switch statements for algorithm selection.

# When you want to follow the Open/Closed Principle (add new algorithms without modifying existing code).

# Common Use Cases
# Payment processing (CreditCard, PayPal, UPI strategies)

# Sorting algorithms (QuickSort, MergeSort, HeapSort)

# Compression (ZIP, RAR, GZIP)

# Route planning in navigation apps (car, walking, cycling modes)

from abc import ABC,abstractmethod

class PaymentStartegy(ABC):
    @abstractmethod
    def pay(self,amount):
        pass

class CreditCard(PaymentStartegy):
    def pay(self,amount):
        return f"Amount paid {amount} using CreditCard"
class UPI(PaymentStartegy):
    def pay(self,amount):
        return f"Amount paid {amount} using UPI"
class PayPal(PaymentStartegy):
    def pay(self,amount):
        return f"Amount paid {amount} using PayPal"
    
class PaymentProcessor:
    def __init__(self,mode: PaymentStartegy):
        self.mode = mode
    def set_mode(self,mode : PaymentStartegy):
        self.mode = mode
    def process_amount(self,amount):
        return self.mode.pay(amount)
    
processor = PaymentProcessor(CreditCard())
print(processor.process_amount(500))
processor.set_mode(UPI())
print(processor.process_amount(300))
processor.set_mode(PayPal())
print(processor.process_amount(100))

        
    