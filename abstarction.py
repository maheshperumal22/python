from abc import ABC, abstractmethod
class car(ABC):
    def start(self):
        pass
class key(car):
    def start(self):
        print("car start")
obj=key()
obj.start()

from abc import ABC, abstractmethod
class atm(ABC):
    def withdrawn(self):
        pass
class pin(atm):
    def withdrawn(self):
        print("payment sucessfull")
obj=pin()
obj.withdrawn()