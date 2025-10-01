class chatBoot:
    def __init__(self):
        self.Username=""
        self.Password=""
        self.loggedIn=False
        self.menu()

    def menu(self):
        print("-------------------------")
        print("1--To signup")
        print("2--To signin")
        print("3--To write a post")
        print("4--To Message a friend")
        choice=int(input("Please Enter Your choice"))
        print(choice)

user=chatBoot()



