# create class by name "Product"
class Product:# Parent Class

    # defined three attributes like name,price and category 
    # using __init__ function of Product class1
    def __init__(self,name,price,category):
        self.name=name
        self.price=price
        self.category=category

    # print the product name, category and its price cost within get_info() method of Product Class
    def get_info(self):
        return f"Product: {self.name} | Category: {self.category} | Price: ₹{self.price}"

    # get calculated discount number based price attribute of Product class
    def apply_discounted(self,percent):
        return self.price+self.price*(percent/100)

# create Class with ElectronicProduct name and inheritance from Product class
class ElectronicProduct(Product):# Child Class
    
    # defined new warranty_info attribute of ElectronicProduct class
    # inherited the name,price,category attributes from Product Class
    def __init__(self,name,price,category,warranty_info):
        super().__init__(name,price,category)
        self.warranty_info=warranty_info

    # Override the get_info() method from Product Class to Electronic Class with new warranty_info attribute and print with different type of style
    def get_info(self):
        return f"Product Name :{self.name} || Price : {self.price} || Category : {self.category} || Warranty_Info : {self.warranty_info} years"

# create Product Class object and calling get_info() method
product = Product("Shirt",760,"Clothes")
print(product.get_info())

# created ElectronicProduct Class and calling Override get_info() method from Product Class
electronic = ElectronicProduct("TV",25000,"electronic","2")
print(electronic.get_info())