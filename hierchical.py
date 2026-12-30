class grandparent:
    def parent(self):
        print("grandparent class")

class parent(grandparent):
    def display(self):
        print("parent class")

class child( grandparent):
    def year(self):
        print("child class")

obj1 = child()
obj2=parent()
obj1.year()
obj1.parent()
obj2.display()
obj2.parent()