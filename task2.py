class paytm:
    def payment(self, amount):
        print("Paytm payment successful")
        print("amount:amount")


class phonepe:
    def payment(self, amount):
        print("PhonePe payment successful")
        print("amount:amount")


class googlepay:
    def payment(self, amount):
        print("Google Pay payment successful")
        print("amount:amount")


def make_payment(payment_object, amount):
    payment_object.payment(amount)


a = paytm()
b = phonepe()
c = googlepay()

make_payment(a, 10000)
make_payment(b, 50000)
make_payment(c, 20000)