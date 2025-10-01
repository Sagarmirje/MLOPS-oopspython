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
        print("___________________________")
        choice=int(input("Please Enter Your choice:"))
        if choice==1:
            self.signup()
        elif choice==2:
            self.signin()
        elif choice==3:
            self.post()
        elif choice==4:
            self.message()
        else :
            exit(0)

    def signup(self):
        user=input("Enter Your UserName please:")
        pwd=input("Enter Your Password:")
        self.Username=user
        self.Password=pwd
        print("You are registered in successfully....")
        self.menu()

    def signin(self):
        if self.Username=="" and self.Password=="":
            print("Please register first than you can sign in")
            self.menu()
        else :
            user=input("Enter your user name/Passwor:")
            pwd=input("Enter your password:")
            if user==self.Username and pwd==self.Password:
                print("Thank you logged in successfully...")
                self.loggedIn=True
                self.menu()
            else :
                print("Invalid userId and password")
                self.menu()

    def post(self):
        if self.loggedIn==True:
            print("Enter Your input here")
            post=input(":")
            print("Your post is uploaded successfully...")
            self.menu()

        else :
            print("To upload post please login and continue....")
            self.menu()

    def message(self):
        if self.loggedIn == True:
            print("Enter Your input here")
            post = input(":")
            print("Your post is uploaded successfully...")
            self.menu()

        else:
            print("To upload post please login and continue....")
            self.menu()







user=chatBoot()



