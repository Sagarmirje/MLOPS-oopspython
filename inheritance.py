#inheritance:inheritance is oops concept that allows derived class(child) to reuse property and methods of base class(parent)

#single level inheritance
#base class
class Animal:
    def __init__(self,name):
        self.name=name

    def work(self):
        print(f"{self.name} is barks")

#derived class
class Dog(Animal):
    def work(self):
        super().work()

dog1=Dog("rocket")
dog1.work()
print("_________________________________")
print("Example of Multilevel inheritance")
#multilevel inheritance
class grandparent:
    def __init__(self,name):
        self.name=name

    def tellstory(self):
        print(f"{self.name} tells a story")

#derived class of grand parent
class parent(grandparent):
    def work(self):
        print(f"{self.name} is working")

class child(parent):
    def play(self):
        print(f"{self.name} is now playing")


child1=child("Sagar")
child1.play()#own methode
child1.work()#inherited from parent class
child1.tellstory()#inherited from grand parent class via parent class


#3)Hierarchical inheritance
print("____________________________")
print("Example of Hierarchical inheritance")
class parent:
    def __init__(self,name):
        self.name=name

    def greet(self):
        print(f"Hello everyone i am {self.name} ")


#derived class 1
class child1(parent):
    def play(self):
        print(f"{self.name} is now playing..")

#derived class 2
class child2(parent):
    def study(self):
        print(f"{self.name} is now studying")


nanda=child2("Nanda")
sanket=child1("Sanket")
nanda.greet()
nanda.study()

sanket.greet()
sanket.play()

print("_________________________")

#4)Multiple inheritance<Daimond level inheritance>
print("Example of multiple inheritance")
class A:
    def __init__(self,name):
        self.name=name

    def greet(self):
        print(f"Hello i am {self.name} this is from A")


#intermediate class1
class B(A):
    def greet(self):
        print(f"Hello i am {self.name} this is from B")
        super().greet()


class C(A):
    def greet(self):
        print(f"Hello i am {self.name} this is from C")
        super().greet()


class D(B,C):
    def greet(self):
        print(f"Hello i am {self.name} and this is from D")
        super().greet()


d=D("Frank")
d.greet()

print("_________________________________________")
print("Hybrid level inheritance.")
print("Same exmple used in multiple level inheritance")

