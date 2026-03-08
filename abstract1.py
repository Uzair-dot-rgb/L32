from abc import ABC, abstractmethod  
class AbstractClass(ABC):
    @abstractmethod
    def abstract_method(self):
        print("I am inside the abstract method")
    def print1(self, x):
        print(f"Value of x is {x}")
class test_class(AbstractClass):
    def abstract_method(self):
        print("I am inside the abstract method of test_class")
object = test_class()
object.abstract_method()
object.print1(10)

        