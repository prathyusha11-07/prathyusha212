from abc import ABC, abstractmethod
class CALBase(ABC):
    @abstractmethod
    def addition(self):
        pass
    @abstractmethod
    def substraction(self):
        pass
    @abstractmethod
    def multiplication(self):
        pass
    @abstractmethod
    def division(self):
        pass
    @abstractmethod
    def modulus(self):
        pass
    @abstractmethod
    def power(self):
        pass
class CAL(CALBase):
    def addition(self):
        a = int(input("Enter the element"))
        b = int(input("Enter the element"))
        print("addition of two numbers",a+b)
        
        
    def substraction(self):
        a = int(input("Enter the element"))
        b = int(input("Enter the element"))
        print("subtraction of two numbers",a-b)
        
    def multiplication(self):
        a = int(input("Enter the element"))
        b = int(input("Enter the element"))
        print("multiplication of two numbers",a*b)
    def division(self):
        a = int(input("Enter the element"))
        b = int(input("Enter the element"))
        print("division of two numbers",a/b)
        
        
    def modulus(self):
        a = int(input("Enter the element"))
        b = int(input("Enter the element"))
        print("modulus of two numbers",a%b)
    def power(self):
        a = int(input("Enter the element"))
        b = int(input("Enter the element"))
        print("power of two numbers",a**b)
        
cal=CAL()
while True:
    print("\n=====CAL======")
    print("addition")
    print("substraction")
    print("multiplication")
    print("division")
    print("modulus")
    print("power")
    choice=int(input("Enter your choice:"))
    if choice == 1:
        cal.addition()
    elif choice == 2:
        cal.substraction()
    elif choice == 3:
        cal.multiplication()
    elif choice == 4:
        cal.division()
    elif choice == 5:
        cal.modulus()
    elif choice == 6:
        cal.power()
        break
    else:
        print("Invalid option")
               
               
               
               
                
        

