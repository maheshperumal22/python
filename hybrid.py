class grandparent:
    def parent(self):
        print("grand parent class")

class parent (grandparent):
    def display(self):
        print("parent class")

class parent2 (grandparent):
    def display2(self):
        print("parent class 2")

class child (parent, parent2):
    def year(self):
        print("child class")

obj = child()
obj.year()
obj.display()
obj.display2()
obj.parent()