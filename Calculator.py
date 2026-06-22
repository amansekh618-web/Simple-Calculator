from abc import ABC, abstractmethod
import time,math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def add(self):
        pass

    @abstractmethod
    def sub(self):
        pass

    @abstractmethod
    def mul(self):
        pass

    @abstractmethod
    def div(self):
        pass

    @abstractmethod
    def trig(self):
        pass

    @abstractmethod
    def roots(self):
        pass

class Rectangle(Shape):
    def __init__(self):
        pass

    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass
    def trig(self):
        pass
    def roots(self):
        pass

    def area(self):
        print("\nThis is a rectangle")
        self.__l = int(input("Enter the Length (cm) ::"))
        self.__b = int(input("Enter the Breadth (cm) ::"))
        return f"\n Area of Rectangle : {self.__l*self.__b}"
    

class circle(Shape):
    def __init__(self):
        pass
    
    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass

    def trig(self):
        pass
    def roots(self):
        pass

    def area(self):
        print("\nThis is a Circle")
        self.__r  = int(input("Enter the radius of Circle in (cm) = "))
        return f'\n Area of a circle : {3.14*self.__r**2}'
    

class Triangle(Shape):
    def __init__(self):
        pass

    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass
    def trig(self):
        pass
    def roots(self):
        pass
    def area(self):
        print("\n This is a Triangle ")
        self.__s = int(input("Enter the Side of Triangle (cm) = "))
        self.__area  = ((3**0.5)/4)*self.__s**2
        return f'\n Area of a Traingle : {self.__area}'

class Arithmetic(Shape):
    def __init__(self):
        pass

    def area(self):
        pass
    def trig(self):
        pass
    def roots(self):
        pass

    def add(self):
        self.__a = eval(input("Enter a :: "))
        self.__b = eval(input("Enter b :: "))

        return f'\n Sum = {self.__a + self.__b}'
    


    def sub(self):
        self.__a = eval(input("Enter a :: "))
        self.__b = eval(input("Enter b :: "))

        return f'\n Sub = {self.__a - self.__b}'
    
    
    def mul(self):
        self.__a = eval(input("Enter a :: "))
        self.__b = eval(input("Enter b :: "))

        return f'\n Sub = {self.__a * self.__b}'
    
    def div(self):
        self.__a = eval(input("Enter a :: "))
        self.__b = eval(input("Enter b :: "))

        return f'\n Sub = {self.__a / self.__b}'
    
class Sin(Shape):
    def __init__(self):
        pass

    def area(self):
        pass
    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass
    def roots(self):
        pass

    def trig(self):
        self.__a = eval(input("Enter the Sin angle in degree : "))
        return f"\n The value of {self.__a} angle is : {math.sin(self.__a)} (in radians)"
    
class Cos(Shape):

    def __init__(self):
        pass

    def area(self):
        pass
    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass
    def roots(self):
        pass

    def trig(self):
        self.__b = eval(input("Enter the Cos angle in degree : "))
        return f"\n The value of {self.__b} angle is : {math.cos(self.__b)} (in radians) "
    
class Tan(Shape):

    def __init__(self):
        pass

    def area(self):
        pass
    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass
    def roots(self):
        pass

    def trig(self):
        self.__c = eval(input("Enter the Tan angle in degree : "))
        return f"\n The value of {self.__c} angle is : {math.tan(self.__c)} (in radians) "
    
class quadratic(Shape):
    
    def __init__(self):
        pass

    def area(self):
        pass
    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass

    def trig(self):
        pass

    def roots(self):
        self.a  = int(input("Enter the coefficient of x^2 :: "))
        self.b = int(input("Enter the coefficient of x :: "))
        self.c = int(input("Enter the constant term :: "))
        self.r1 = (- self.b + (self.b**2 - 4*self.a*self.c)**0.5) / (2*self.a)
        self.r2 = (- self.b - (self.b**2 - 4*self.a*self.c)**0.5) / (2*self.a)

        return f'\n The Root R1 = {self.r1} || The Root R2 = {self.r2}'
    
class Cubic(Shape):
    def __init__(self):
        pass

    def area(self):
        pass
    def add(self):
        pass
    def sub(self):
        pass
    def mul(self):
        pass
    def div(self):
        pass

    def trig(self):
        pass

    def roots(self):
        self.a = int(input("Enter the coefficient of x^3 :: "))
        self.b = int(input("enter the coefficient of x^2 :: "))
        self.c = int(input("Enter the coefficient of x :: "))
        self.d = int(input("enter constant :: "))


        self.p = ((3*self.a*self.c) - self.b**2 ) / 3*self.a**2

        self.q = ((2*self.b**3) - (9*self.a*self.b*self.c) + ((27*self.a**2)*self.d)) / 27*self.a**3

        self.cardano = (-self.q/2 + ((self.q/2)**2 + (self.p/3)**3)**0.5)**0.33 + (-self.q/2 - ((self.q/2)**2 + (self.p/3)**3)**0.5)**0.33 - self.b/self.a*3



        return f'\n One Root = {self.cardano} | the other 2 can be founded by complex roots'
        






while True:
    print("\n\n---------- ~X~ Calculator -----------")


    print("\n1. Areas")
    print("2. Arithmetic")
    print("3. Trignometric Functions")
    print("4. Roots ")
    print("5. Exit ")

    choice = int(input("\n Select :: "))


    if choice ==1:
        while True:
            print("\n===========Area Calculator==========")
            print("\n1. Area of Rectangle ")
            print("2. Area of Circle ")
            print("3. Area of Triangle")
            print("4.Exit")

            choice0 = int(input("\nSelect  :: "))
            if choice0 == 1:
                oo = Rectangle()
                print(oo.area())

            elif choice0 == 2:
                oo1 = circle()
                print(oo1.area())

            elif choice0 == 3:
                oo2 = Triangle()
                print(oo2.area())

            elif choice0 == 4:
                time.sleep(1)
                break

    elif choice == 2:
        while True:
            print("\n======Arithmetic operations======")
            print("\n1. Sum")
            print("2.Subtraction")
            print("3.Multiplication")
            print("4.Division")
            print("5.Exit Arithmetic")

            choice1 = int(input("\n Select = "))

            if choice1 == 1:
                o4  = Arithmetic()
                print(o4.add())
            
            elif choice1 == 2:
                o4  = Arithmetic()
                print(o4.sub())

            elif choice1 == 3:
                o4  = Arithmetic()
                print(o4.mul())

            elif choice1 == 4:
                o4  = Arithmetic()
                print(o4.div())

            elif choice1 == 5:
                time.sleep(1)
                break
            
    elif choice == 3:
        while True:
            print("\n======Trignometric operations======")
            print("\n1.Sin")
            print("2.Cos")
            print("3.Tan")
            print("4.Exit")

            choice2 = int(input("\n Select :: "))
            if choice2 == 1:
                o5 = Sin()
                print(o5.trig())
            
            elif choice2 == 2:
                o6  = Cos()
                print(o6.trig())

            elif choice2 == 3:
                o7 = Tan()
                print(o7.trig())


            elif choice2 == 4:
                time.sleep(1)
                break

    
    elif choice == 4:
        while True:
            print("\n========Root Finder========")
            print("\n1.Quadratic")
            print("2.Cubic")
            print('3.Exit')

            choice3 = int(input("\nSelect :: "))
            if choice3 == 1:
                o8 = quadratic()
                print(o8.roots())

            elif choice3 == 2:
                o9 = Cubic()
                print(o9.roots())

            elif choice3==3:
                time.sleep(1)
                break

    elif choice == 5:
        time.sleep(1)
        break

