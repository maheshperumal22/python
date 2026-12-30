class parent:
    def animal(self):
        print("animal wildliife")
class child(parent):
    def animal(self):
        print("pet")
obj=child()
obj.animal()