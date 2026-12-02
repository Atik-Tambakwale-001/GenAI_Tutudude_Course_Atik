# create Product Class
class Product:
    #create three attributes like name,price and category
    def __init__(self,name,price,category):
        self.name=name
        self.price=price
        self.category=category

    # defined method for add inbuild function for addition (+) of two objects
    def __add__(self,other):
        return Product(self.name+" & "+other.name,self.price+other.price,self.category+" & "+other.category)

    # print all class attributes with string inbuild function
    def __str__(self):
        return f"{self.name} is price {self.price} and category is {self.category}"

# create first Product Object with defined three attributes values
product1 = Product("TV",25000,"electronic")

# create second Product Object with defined three attributes values
product2 = Product("Shirt",780,"fashion")

# add operator overloading based on defind add inbuild function within Product Class
total_product=product1+product2

print(product1)
print(product2)
print(total_product)
