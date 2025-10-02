#Encapsulation:Wrapping a data(variables) and methods into single unit(class) and restricting direct access to some data
#to protecct it from out side interface

class student:
    def __init__(self,name,marks):
        self.name=name
        self.__marks=marks

    def print_details(self):
        print(f"Student name:{self.name} and marks:{self.__marks}")

sagar=student("Sagar",99)
sagar.print_details()
print("out side class...")
print(f"name:{sagar.name}")
#print(f"marks{sagar.__marks}") this line will show error becuse data is encapsulated
print("To access this we nee to make getter and seter methods")

class bank:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance

    def get_balance(self):
        return self.__balance

    def set_balance(self,balance):
        self.__balance=balance

user1=bank("siddu",5000)
print(f"name:{user1.name} and balance:{user1.get_balance()}")
user1.set_balance(10000)
print(f"name:{user1.name} and balance:{user1.get_balance()}")


