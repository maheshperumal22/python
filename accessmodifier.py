class product:
    def __init__(self):
        self.name ="laptop"
        self._price ="55000"
        self.__brand ="asus"

m = product()
print(m.name)
print(m._price)
print(m._product__brand)
