class product:

    def __init__(self):
        self.__name="name"
        self.price="price"

    def display(self):
        print("product Name", self.__name)
        print("product price", self.price)

    def setter(self,name):
        self.__name = name

    def gette(self):
        print(self.__name)

a = product()
a.display()
a.setter("xxx")
a.gette()