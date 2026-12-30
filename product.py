class product:

    def __init__(self, name, price):
        self.__name="name"
        self.price="price"

    def display(self):
        print("product Name", self.__name)
        print("product price", self.price)

p1 = product("laptop",55000)
p1.display()
p1.name="yyy"

class subproduct(product):
    def show(self):
        print(self._name)
        print(self.price)

p1 = subproduct()
p1.show()