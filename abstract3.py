class Animal:
    def move(self):
        pass
class Human(Animal):
    def move(self):
        print("I can walk and run")
class Snake(Animal):
    def move (self):
        print("I can crawl")
class Dog(Animal):
    def move(self):
        print("I can bark and run")
R = Human()
R.move()
S = Snake()
S.move()
D = Dog()
D.move()
