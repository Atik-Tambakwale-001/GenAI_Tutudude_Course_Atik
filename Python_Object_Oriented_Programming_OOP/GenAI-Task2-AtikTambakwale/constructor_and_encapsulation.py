# create class by the "Product" class name
class Product:

    # defined price attribute in private member
    def __init__(self,price):
        self.__price=price

    # print price with private member type using get_price() method of Product class
    def get_price(self):
        return f"The Product Price:{self.__price}"

    # Updated new price with new_price is greater than zero
    # print new product price using set_price() method of Product Class
    def set_price(self,new_price):
        self.__price = new_price
        if new_price>0:
            self.__price=new_price     
        return f"The Product has updated new price:{self.__price}"

# create Product Class object with 150 value
product = Product(150)

# print value passed price attribute using calling get_price() method of Product class
print(product.get_price())

# print and update product price attribute using calling set_price() method of Product Class
print(product.set_price(40))
