# create class by name "Product"
class Product:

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

product_obj = Product("Watch",1200,"Fashion")
print(product_obj.get_info())

product_obj1 = Product("TV",25000,"Electronic")
print(product_obj1.get_info())

print(f"After Discounted price :{product_obj1.apply_discounted(30)}")
