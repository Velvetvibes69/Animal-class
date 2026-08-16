from abc import ABC, abstractmethod
class Animal(ABC):
    def move(self):
        pass

class Cat(Animal):
    def move(self):
        print("I can meow")

class Kiwi(Animal):
    def move(self):
        print("I can chirp")

class Snake(Animal):
    def move(self):
        print("I can slither")

class Dinosaur(Animal):
    def move(self):
        print("I can roar")

C = Cat()
C.move()

K = Kiwi()
K.move()

S = Snake()
S.move()

D = Dinosaur()
D.move()