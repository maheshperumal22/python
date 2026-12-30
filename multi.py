class grandparent:
    def display(self):
        print("grandparent class")

class parent(grandparent):
    def display(self):
        print("parent class")

class child(parent):
    def year(self):
        print("child class")

obj = child()
obj.year()
obj.display()
