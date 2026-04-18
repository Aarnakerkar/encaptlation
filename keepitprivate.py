class myclass:
    __a=2
    def __b(self):
        print("i am inside my class")
    def hello(self):
        print("private variable is",myclass.__a)
obj=myclass()
obj.hello()
obj.__b