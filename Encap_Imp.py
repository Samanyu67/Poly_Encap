class computer:
    def __init__(self):
        self.__maxprice = 2000

    def sell(self):
        print("The selling price is {}".format(self.__maxprice))

    def setmaxprice(self, price):
        self.__maxprice = price

item = computer()
item.sell()

item.__maxprice = 2001
item.sell()

item.setmaxprice(2001)
item.sell()