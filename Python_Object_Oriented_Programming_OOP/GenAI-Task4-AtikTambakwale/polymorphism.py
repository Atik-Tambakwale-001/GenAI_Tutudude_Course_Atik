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

# create Laptop Class and Inherited from Product class as Parent class
class Laptop(Product): # Child Class
    # Inherited name,price,category from Product Class
    # defined laptop_type new attribute in the Laptop Class
    def __init__(self,name,price,category,laptop_type):
        super().__init__(name,price,category)
        self.laptop_type=laptop_type
    # print all attribute and include new attribute of Laptop Class
    # It Override get_info() method in the Laptop from Product Class
    def get_info(self):
        return f"Laptop Config Name : {self.name} || Price :{self.price} || Category : {self.category} || Laptop Type: {self.laptop_type}"

# create Mobile Class and Inherited from Product class as Parent class
class Mobile(Product):
    def __init__(self,name,price,category,brand):
       super().__init__(name,price,category)
       self.brand = brand

    # print all attribute and include new attribute of Mobile Class
    # It Override get_info() method in the Mobile from Product Class
    def get_info(self):
        return f"Mobile Details Name : {self.name} || Price : {self.price} || Category : {self.category} || Brand Name : {self.brand}"

# create objects of the Product,Laptop,Mobile Classes
product = Product("shirt",780,"clothes")
laptop = Laptop("Lenovo",68000,"Electronic","Notebook")
mobile = Mobile("Nord 5",45000,"Electronic","OnePlus")

#create objects list
objects_list =[product,laptop,mobile]
for object in objects_list:
    print(object.get_info())
