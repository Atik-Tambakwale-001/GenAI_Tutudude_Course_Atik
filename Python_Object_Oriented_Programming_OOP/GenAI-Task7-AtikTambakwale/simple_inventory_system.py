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

class Inventory:
    def __init__(self,products=[]):
        self.products=products

    def add_product(self,product):
        self.products.append(product)
        print(f"{product.name} added successfully!")

    def remove_product(self,name):
        for product in self.products:
            if product.name.lower() == name.lower():
                self.products.remove(product)
                print(f"{name} removed successfully!")
                return

        print(f"{name} not found!")

    def get_total_value(self):
        return sum(product.price for product in self.products)

    def show_all_product(self):
        if len(self.products) == 0:
            print("Inventory is empty!")
            return
        
        count=1
        for product_info in self.products:
            print(f"Product {count} name:{product_info.name}")
            count+=1

class Store:
    def __init__(self,store_name):
        self.store_name=store_name
        self.inventory=Inventory()

    def add_new_product(self):
        name=input("Enter Product Name:")
        price = int(input("Enter Product Price:"))
        category = input("Enter Product Category:")

        product = Product(name, price, category)
        self.inventory.add_product(product)

    def show_summary(self):
        total_item = len(self.inventory.products)
        total_item_value = self.inventory.get_total_value()
        print("\n========== STORE SUMMARY ==========")
        print(f"Total Products: {total_item}")
        print(f"Total Value: ₹{total_item_value}")
        print("===================================")

# -------- Main Program --------

# 1. Create Store object
store = Store("Atik General Store")

# 2. Create Product objects
product1 = Product("Laptop", 50000, "Electronics")
product2 = Product("Mobile", 20000, "Electronics")
product3 = Product("Shoes", 2000, "Fashion")

# 3. Add products
store.inventory.add_product(product1)
store.inventory.add_product(product2)
store.inventory.add_product(product3)

# 4. Display all products
print("\n----- ALL PRODUCTS -----")
store.inventory.show_all_product()

# 5. Calculate total value
print("\nTotal Inventory Value:",
      store.inventory.get_total_value())

# 6. Apply discount
print("\nLaptop price after 10 percentage discount:",
      product1.apply_discounted(10))

# 7. Remove product
store.inventory.remove_product("Shoes")

# 8. Show summary
store.show_summary()

# 9. Add product using user input
store.add_new_product()

# 10. Show updated products
store.inventory.show_all_product()
store.show_summary()
